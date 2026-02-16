# Developer: Darkstar Boii Sahiil - Enhanced Database System
# Features: File Uploads, Advanced Logging, Health Monitoring, Auto-Restart

import sqlite3
import hashlib
from pathlib import Path
from cryptography.fernet import Fernet
import os
import json
from datetime import datetime

DB_PATH = Path(__file__).parent / 'users.db'
ENCRYPTION_KEY_FILE = Path(__file__).parent / '.encryption_key'
UPLOAD_DIR = Path(__file__).parent / 'uploads'
LOG_DIR = Path(__file__).parent / 'logs'

# Create necessary directories
UPLOAD_DIR.mkdir(exist_ok=True)
LOG_DIR.mkdir(exist_ok=True)

def get_encryption_key():
    """Get or create encryption key for cookie storage"""
    if ENCRYPTION_KEY_FILE.exists():
        with open(ENCRYPTION_KEY_FILE, 'rb') as f:
            return f.read()
    else:
        key = Fernet.generate_key()
        with open(ENCRYPTION_KEY_FILE, 'wb') as f:
            f.write(key)
        return key

ENCRYPTION_KEY = get_encryption_key()
cipher_suite = Fernet(ENCRYPTION_KEY)

def init_db():
    """Initialize database with all required tables"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Users table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            last_login TIMESTAMP,
            is_active INTEGER DEFAULT 1
        )
    ''')
    
    # Enhanced user configurations table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS user_configs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            chat_id TEXT,
            name_prefix TEXT,
            delay INTEGER DEFAULT 30,
            cookies_encrypted TEXT,
            messages TEXT,
            message_source TEXT DEFAULT 'manual',
            automation_running INTEGER DEFAULT 0,
            locked_group_name TEXT,
            locked_nicknames TEXT,
            lock_enabled INTEGER DEFAULT 0,
            auto_restart_enabled INTEGER DEFAULT 1,
            max_messages_per_hour INTEGER DEFAULT 100,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # File uploads table for message files
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS message_files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            filename TEXT NOT NULL,
            file_path TEXT NOT NULL,
            message_count INTEGER DEFAULT 0,
            is_active INTEGER DEFAULT 1,
            upload_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # Automation logs table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS automation_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            log_level TEXT DEFAULT 'INFO',
            message TEXT NOT NULL,
            process_id TEXT,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # System health monitoring table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS system_health (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            process_id TEXT,
            status TEXT DEFAULT 'running',
            messages_sent INTEGER DEFAULT 0,
            messages_failed INTEGER DEFAULT 0,
            last_message_time TIMESTAMP,
            uptime_seconds INTEGER DEFAULT 0,
            memory_usage_mb REAL DEFAULT 0,
            cpu_usage_percent REAL DEFAULT 0,
            last_check TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users(id)
        )
    ''')
    
    # Ensure columns exist for backward compatibility
    add_column_if_not_exists(cursor, 'user_configs', 'automation_running', 'INTEGER DEFAULT 0')
    add_column_if_not_exists(cursor, 'user_configs', 'locked_group_name', 'TEXT')
    add_column_if_not_exists(cursor, 'user_configs', 'locked_nicknames', 'TEXT')
    add_column_if_not_exists(cursor, 'user_configs', 'lock_enabled', 'INTEGER DEFAULT 0')
    add_column_if_not_exists(cursor, 'user_configs', 'auto_restart_enabled', 'INTEGER DEFAULT 1')
    add_column_if_not_exists(cursor, 'user_configs', 'max_messages_per_hour', 'INTEGER DEFAULT 100')
    add_column_if_not_exists(cursor, 'user_configs', 'message_source', "TEXT DEFAULT 'manual'")
    
    conn.commit()
    conn.close()

def add_column_if_not_exists(cursor, table_name, column_name, column_def):
    """Helper function to add column if it doesn't exist"""
    try:
        cursor.execute(f'ALTER TABLE {table_name} ADD COLUMN {column_name} {column_def}')
    except sqlite3.OperationalError:
        pass  # Column already exists

def hash_password(password):
    """Hash password using SHA-256"""
    return hashlib.sha256(password.encode()).hexdigest()

def encrypt_cookies(cookies):
    """Encrypt cookies for secure storage"""
    if not cookies:
        return None
    return cipher_suite.encrypt(cookies.encode()).decode()

def decrypt_cookies(encrypted_cookies):
    """Decrypt cookies"""
    if not encrypted_cookies:
        return ""
    try:
        return cipher_suite.decrypt(encrypted_cookies.encode()).decode()
    except:
        return ""

def create_user(username, password):
    """Create new user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    try:
        password_hash = hash_password(password)
        cursor.execute('INSERT INTO users (username, password_hash) VALUES (?, ?)', 
                      (username, password_hash))
        user_id = cursor.lastrowid
        
        cursor.execute('''
            INSERT INTO user_configs (user_id, chat_id, name_prefix, delay, messages)
            VALUES (?, ?, ?, ?, ?)
        ''', (user_id, '', '', 30, ''))
        
        conn.commit()
        conn.close()
        return True, "Account created successfully!"
    except sqlite3.IntegrityError:
        conn.close()
        return False, "Username already exists!"
    except Exception as e:
        conn.close()
        return False, f"Error: {str(e)}"

def verify_user(username, password):
    """Verify user credentials using SHA-256"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('SELECT id, password_hash, is_active FROM users WHERE username = ?', (username,))
    user = cursor.fetchone()
    
    if user and user[1] == hash_password(password) and user[2]:
        # Update last login
        cursor.execute('UPDATE users SET last_login = CURRENT_TIMESTAMP WHERE id = ?', (user[0],))
        conn.commit()
        conn.close()
        return user[0]
    conn.close()
    return None

def get_user_config(user_id):
    """Get complete user configuration"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT chat_id, name_prefix, delay, cookies_encrypted, messages, 
               automation_running, auto_restart_enabled, max_messages_per_hour,
               message_source
        FROM user_configs WHERE user_id = ?
    ''', (user_id,))
    
    config = cursor.fetchone()
    conn.close()
    
    if config:
        return {
            'chat_id': config[0] or '',
            'name_prefix': config[1] or '',
            'delay': config[2] or 30,
            'cookies': decrypt_cookies(config[3]),
            'messages': config[4] or '',
            'automation_running': config[5] or 0,
            'auto_restart_enabled': bool(config[6]) if config[6] is not None else True,
            'max_messages_per_hour': config[7] or 100,
            'message_source': config[8] or 'manual'
        }
    return None

def update_user_config(user_id, chat_id, name_prefix, delay, cookies, messages, 
                       message_source='manual', auto_restart=None, max_messages=None):
    """Update user configuration"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    encrypted_cookies = encrypt_cookies(cookies)
    
    query = '''
        UPDATE user_configs 
        SET chat_id = ?, name_prefix = ?, delay = ?, cookies_encrypted = ?, 
            messages = ?, message_source = ?, updated_at = CURRENT_TIMESTAMP
    '''
    params = [chat_id, name_prefix, delay, encrypted_cookies, messages, message_source]
    
    if auto_restart is not None:
        query += ', auto_restart_enabled = ?'
        params.append(1 if auto_restart else 0)
    
    if max_messages is not None:
        query += ', max_messages_per_hour = ?'
        params.append(max_messages)
    
    query += ' WHERE user_id = ?'
    params.append(user_id)
    
    cursor.execute(query, params)
    conn.commit()
    conn.close()

# File Management Functions
def save_uploaded_file(user_id, file):
    """Save uploaded message file"""
    try:
        # Generate unique filename
        file_extension = file.name.split('.')[-1].lower()
        unique_filename = f"{user_id}_{datetime.now().strftime('%Y%m%d_%H%M%S')}_{file.name}"
        file_path = UPLOAD_DIR / unique_filename
        
        # Save file
        with open(file_path, 'wb') as f:
            f.write(file.getbuffer())
        
        # Read and count messages
        with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
            content = f.read()
            message_count = len([line.strip() for line in content.split('\n') if line.strip()])
        
        # Store in database
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()
        
        # Deactivate old files for this user
        cursor.execute('UPDATE message_files SET is_active = 0 WHERE user_id = ?', (user_id,))
        
        cursor.execute('''
            INSERT INTO message_files (user_id, filename, file_path, message_count, is_active)
            VALUES (?, ?, ?, ?, 1)
        ''', (user_id, file.name, str(file_path), message_count))
        
        file_id = cursor.lastrowid
        conn.commit()
        conn.close()
        
        return True, file_id, message_count, content
    except Exception as e:
        return False, None, 0, str(e)

def get_active_message_file(user_id):
    """Get active message file content"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT file_path FROM message_files 
        WHERE user_id = ? AND is_active = 1 
        ORDER BY upload_date DESC LIMIT 1
    ''', (user_id,))
    
    result = cursor.fetchone()
    conn.close()
    
    if result:
        try:
            with open(result[0], 'r', encoding='utf-8', errors='ignore') as f:
                return f.read()
        except:
            return None
    return None

def get_all_user_files(user_id):
    """Get all uploaded files for a user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT id, filename, message_count, upload_date, is_active
        FROM message_files WHERE user_id = ?
        ORDER BY upload_date DESC
    ''', (user_id,))
    
    files = cursor.fetchall()
    conn.close()
    
    return [
        {
            'id': f[0],
            'filename': f[1],
            'message_count': f[2],
            'upload_date': f[3],
            'is_active': bool(f[4])
        }
        for f in files
    ]

def set_active_file(user_id, file_id):
    """Set a file as active"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('UPDATE message_files SET is_active = 0 WHERE user_id = ?', (user_id,))
    cursor.execute('UPDATE message_files SET is_active = 1 WHERE id = ? AND user_id = ?', 
                   (file_id, user_id))
    
    conn.commit()
    conn.close()

def delete_file(user_id, file_id):
    """Delete a message file"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Get file path
    cursor.execute('SELECT file_path FROM message_files WHERE id = ? AND user_id = ?', 
                   (file_id, user_id))
    result = cursor.fetchone()
    
    if result:
        try:
            os.remove(result[0])
        except:
            pass
    
    cursor.execute('DELETE FROM message_files WHERE id = ? AND user_id = ?', 
                   (file_id, user_id))
    
    conn.commit()
    conn.close()

# Logging Functions
def add_automation_log(user_id, log_level, message, process_id='AUTO-1'):
    """Add an automation log entry"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT INTO automation_logs (user_id, log_level, message, process_id)
        VALUES (?, ?, ?, ?)
    ''', (user_id, log_level, message, process_id))
    
    conn.commit()
    conn.close()

def get_recent_logs(user_id, limit=100):
    """Get recent automation logs"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT log_level, message, process_id, timestamp
        FROM automation_logs WHERE user_id = ?
        ORDER BY timestamp DESC LIMIT ?
    ''', (user_id, limit))
    
    logs = cursor.fetchall()
    conn.close()
    
    return [
        {
            'level': l[0],
            'message': l[1],
            'process_id': l[2],
            'timestamp': l[3]
        }
        for l in logs
    ]

def clear_old_logs(user_id, days=7):
    """Clear logs older than specified days"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        DELETE FROM automation_logs 
        WHERE user_id = ? AND timestamp < datetime('now', ?)
    ''', (user_id, f'-{days} days'))
    
    conn.commit()
    conn.close()

# System Health Functions
def update_health_stats(user_id, process_id, messages_sent, messages_failed, 
                        memory_usage, cpu_usage, status='running'):
    """Update system health statistics"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        INSERT OR REPLACE INTO system_health 
        (id, user_id, process_id, status, messages_sent, messages_failed,
         last_message_time, memory_usage_mb, cpu_usage_percent, last_check)
        VALUES (
            (SELECT id FROM system_health WHERE user_id = ? AND process_id = ?),
            ?, ?, ?, ?, ?, CURRENT_TIMESTAMP, ?, ?, CURRENT_TIMESTAMP
        )
    ''', (user_id, process_id, user_id, process_id, status, messages_sent, 
          messages_failed, memory_usage, cpu_usage))
    
    conn.commit()
    conn.close()

def get_health_stats(user_id):
    """Get system health statistics"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT process_id, status, messages_sent, messages_failed,
               last_message_time, memory_usage_mb, cpu_usage_percent, last_check
        FROM system_health WHERE user_id = ?
        ORDER BY last_check DESC LIMIT 1
    ''', (user_id,))
    
    result = cursor.fetchone()
    conn.close()
    
    if result:
        return {
            'process_id': result[0],
            'status': result[1],
            'messages_sent': result[2],
            'messages_failed': result[3],
            'last_message_time': result[4],
            'memory_usage_mb': result[5],
            'cpu_usage_percent': result[6],
            'last_check': result[7]
        }
    return None

def clear_health_history(user_id):
    """Clear health history for a user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('DELETE FROM system_health WHERE user_id = ?', (user_id,))
    
    conn.commit()
    conn.close()

# Automation State Functions
def set_automation_running(user_id, is_running, process_id='AUTO-1'):
    """Set automation running state for a user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE user_configs 
        SET automation_running = ?, updated_at = CURRENT_TIMESTAMP
        WHERE user_id = ?
    ''', (1 if is_running else 0, user_id))
    
    conn.commit()
    conn.close()

def get_automation_running(user_id):
    """Get automation running state for a user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('SELECT automation_running FROM user_configs WHERE user_id = ?', (user_id,))
    result = cursor.fetchone()
    conn.close()
    
    return bool(result[0]) if result else False

def get_username(user_id):
    """Get username by user ID"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('SELECT username FROM users WHERE id = ?', (user_id,))
    user = cursor.fetchone()
    conn.close()
    
    return user[0] if user else None

# Lock Configuration Functions
def get_lock_config(user_id):
    """Get lock configuration for a user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        SELECT chat_id, locked_group_name, locked_nicknames, lock_enabled, cookies_encrypted
        FROM user_configs WHERE user_id = ?
    ''', (user_id,))
    
    config = cursor.fetchone()
    conn.close()
    
    if config:
        try:
            nicknames = json.loads(config[2]) if config[2] else {}
        except:
            nicknames = {}
        
        return {
            'chat_id': config[0] or '',
            'locked_group_name': config[1] or '',
            'locked_nicknames': nicknames,
            'lock_enabled': bool(config[3]),
            'cookies': decrypt_cookies(config[4])
        }
    return None

def update_lock_config(user_id, chat_id, locked_group_name, locked_nicknames, cookies=None):
    """Update complete lock configuration including chat_id and cookies"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    nicknames_json = json.dumps(locked_nicknames)
    
    if cookies is not None:
        encrypted_cookies = encrypt_cookies(cookies)
        cursor.execute('''
            UPDATE user_configs 
            SET chat_id = ?, locked_group_name = ?, locked_nicknames = ?, 
                cookies_encrypted = ?, updated_at = CURRENT_TIMESTAMP
            WHERE user_id = ?
        ''', (chat_id, locked_group_name, nicknames_json, encrypted_cookies, user_id))
    else:
        cursor.execute('''
            UPDATE user_configs 
            SET chat_id = ?, locked_group_name = ?, locked_nicknames = ?, updated_at = CURRENT_TIMESTAMP
            WHERE user_id = ?
        ''', (chat_id, locked_group_name, nicknames_json, user_id))
    
    conn.commit()
    conn.close()

def set_lock_enabled(user_id, enabled):
    """Enable or disable the lock system"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('''
        UPDATE user_configs 
        SET lock_enabled = ?, updated_at = CURRENT_TIMESTAMP
        WHERE user_id = ?
    ''', (1 if enabled else 0, user_id))
    
    conn.commit()
    conn.close()

def get_lock_enabled(user_id):
    """Check if lock is enabled for a user"""
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    cursor.execute('SELECT lock_enabled FROM user_configs WHERE user_id = ?', (user_id,))
    result = cursor.fetchone()
    conn.close()
    
    return bool(result[0]) if result else False

# Initialize DB on import
init_db()