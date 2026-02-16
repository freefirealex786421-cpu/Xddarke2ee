# Developer: Darkstar Boii Sahiil - Premium E2EE Automation System
# Features: File Uploads, Modern Design, Nonstop Running, Health Monitoring

import streamlit as st
import time
import threading
import uuid
import hashlib
import os
import json
import psutil
from pathlib import Path
from datetime import datetime, timedelta
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import database as db
import requests

# Page Configuration
st.set_page_config(
    page_title="Darkstar E2EE Premium",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium CSS Styling
premium_css = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800;900&family=JetBrains+Mono:wght@400;500;600&display=swap');

* {
    font-family: 'Inter', sans-serif !important;
}

/* 🎨 PREMIUM BACKGROUND */
.stApp {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    background-attachment: fixed;
}

/* 🏠 MAIN CONTAINER - GLASSMORPHISM */
.main .block-container {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 24px;
    padding: 40px;
    border: 1px solid rgba(255, 255, 255, 0.3);
    box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25);
    backdrop-filter: blur(10px);
}

/* 🌟 HEADER - GRADIENT */
.main-header {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    border-radius: 20px;
    padding: 50px 30px;
    text-align: center;
    box-shadow: 0 10px 40px rgba(102, 126, 234, 0.4);
    margin-bottom: 30px;
    animation: slideDown 0.6s ease;
}

.main-header h1 {
    color: white;
    font-size: 3.5rem;
    font-weight: 900;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.2);
    margin-bottom: 10px;
}

.main-header p {
    color: rgba(255, 255, 255, 0.95);
    font-size: 1.3rem;
    font-weight: 500;
    letter-spacing: 1px;
}

@keyframes slideDown {
    from {opacity: 0; transform: translateY(-20px);}
    to {opacity: 1; transform: translateY(0);}
}

/* 📝 INPUT FIELDS - MODERN */
.stTextInput>div>div>input,
.stTextArea>div>div>textarea,
.stNumberInput>div>div>input {
    background: #f8fafc;
    border-radius: 12px;
    padding: 16px;
    border: 2px solid #e2e8f0;
    color: #1e293b;
    font-size: 1rem;
    transition: all 0.3s ease;
    font-weight: 500;
}

.stTextInput>div>div>input:focus,
.stTextArea>div>div>textarea:focus,
.stNumberInput>div>div>input:focus {
    border-color: #667eea;
    box-shadow: 0 0 0 4px rgba(102, 126, 234, 0.1);
    outline: none;
}

label {
    color: #334155 !important;
    font-weight: 700 !important;
    font-size: 0.95rem !important;
}

/* 🔘 BUTTON - PREMIUM */
.stButton>button {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    font-weight: 700;
    font-size: 1.05rem;
    padding: 14px 28px;
    border-radius: 12px;
    border: none;
    transition: all 0.3s ease;
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.4);
    cursor: pointer;
}

.stButton>button:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 25px rgba(102, 126, 234, 0.5);
}

.stButton>button:disabled {
    background: #cbd5e1;
    cursor: not-allowed;
    transform: none;
    box-shadow: none;
}

/* 📑 TABS - CLEAN */
.stTabs [data-baseweb="tab-list"] {
    background: #f1f5f9;
    border-radius: 16px;
    padding: 8px;
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    border-radius: 12px;
    padding: 14px 28px;
    font-weight: 600;
    color: #64748b;
    transition: all 0.3s ease;
}

.stTabs [aria-selected="true"] {
    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    color: white;
    box-shadow: 0 4px 15px rgba(102, 126, 234, 0.3);
}

/* 🖼️ FILE UPLOAD */
.stFileUploader {
    background: #f8fafc;
    border: 2px dashed #667eea;
    border-radius: 16px;
    padding: 30px;
}

/* 📊 METRICS */
.metric-container {
    background: linear-gradient(135deg, #f8fafc 0%, #f1f5f9 100%);
    border-radius: 16px;
    padding: 24px;
    border: 2px solid #e2e8f0;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.05);
}

[data-testid="stMetricValue"] {
    font-size: 2.5rem !important;
    font-weight: 800 !important;
    color: #1e293b !important;
}

[data-testid="stMetricLabel"] {
    font-size: 1rem !important;
    font-weight: 600 !important;
    color: #64748b !important;
}

/* 🖥️ CONSOLE */
.console-output {
    background: #0f172a;
    border-radius: 16px;
    padding: 24px;
    font-family: 'JetBrains Mono', monospace;
    max-height: 500px;
    color: #e2e8f0;
    overflow-y: auto;
    box-shadow: inset 0 2px 10px rgba(0, 0, 0, 0.3);
    border: 2px solid #334155;
}

.console-line {
    padding: 8px 12px;
    border-radius: 8px;
    margin-bottom: 6px;
    font-weight: 500;
    font-size: 0.9rem;
    line-height: 1.5;
}

.console-line.info {
    background: rgba(59, 130, 246, 0.1);
    border-left: 4px solid #3b82f6;
    color: #93c5fd;
}

.console-line.success {
    background: rgba(34, 197, 94, 0.1);
    border-left: 4px solid #22c55e;
    color: #86efac;
}

.console-line.error {
    background: rgba(239, 68, 68, 0.1);
    border-left: 4px solid #ef4444;
    color: #fca5a5;
}

.console-line.warning {
    background: rgba(234, 179, 8, 0.1);
    border-left: 4px solid #eab308;
    color: #fde047;
}

/* ✅ SUCCESS / ❌ ERROR BOX */
.success-box {
    background: linear-gradient(135deg, #dcfce7 0%, #bbf7d0 100%);
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    color: #166534;
    font-weight: 700;
    border: 2px solid #86efac;
}

.error-box {
    background: linear-gradient(135deg, #fee2e2 0%, #fecaca 100%);
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    color: #991b1b;
    font-weight: 700;
    border: 2px solid #fca5a5;
}

.warning-box {
    background: linear-gradient(135deg, #fef3c7 0%, #fde68a 100%);
    border-radius: 12px;
    padding: 20px;
    text-align: center;
    color: #92400e;
    font-weight: 700;
    border: 2px solid #fde047;
}

/* 🎯 SIDEBAR */
.css-1d391kg {
    background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%);
}

/* 📱 RESPONSIVE */
@media (max-width: 768px) {
    .main-header h1 {
        font-size: 2rem;
    }
    .main .block-container {
        padding: 20px;
    }
}

/* 🎨 ANIMATIONS */
@keyframes pulse {
    0%, 100% { opacity: 1; }
    50% { opacity: 0.5; }
}

.running-indicator {
    animation: pulse 2s infinite;
    color: #22c55e;
    font-weight: 800;
}

/* 📊 PROGRESS BAR */
.stProgress > div > div > div {
    background: linear-gradient(90deg, #667eea 0%, #764ba2 100%);
    border-radius: 8px;
}

/* 🎯 ALERT BOXES */
.stAlert {
    border-radius: 12px;
    border: none;
    box-shadow: 0 4px 15px rgba(0, 0, 0, 0.1);
}
</style>
"""
st.markdown(premium_css, unsafe_allow_html=True)

# Session State Initialization
if 'logged_in' not in st.session_state:
    st.session_state.logged_in = False
if 'user_id' not in st.session_state:
    st.session_state.user_id = None
if 'username' not in st.session_state:
    st.session_state.username = None
if 'automation_running' not in st.session_state:
    st.session_state.automation_running = False
if 'logs' not in st.session_state:
    st.session_state.logs = []
if 'message_count' not in st.session_state:
    st.session_state.message_count = 0
if 'process_id' not in st.session_state:
    st.session_state.process_id = f"AUTO-{uuid.uuid4().hex[:6].upper()}"
if 'start_time' not in st.session_state:
    st.session_state.start_time = None

class AutomationState:
    def __init__(self):
        self.running = False
        self.message_count = 0
        self.logs = []
        self.message_rotation_index = 0
        self.process_id = st.session_state.process_id
        self.user_id = None

if 'automation_state' not in st.session_state:
    st.session_state.automation_state = AutomationState()

if 'auto_start_checked' not in st.session_state:
    st.session_state.auto_start_checked = False

def log_message(msg, level='INFO', automation_state=None):
    """Enhanced logging with database storage"""
    timestamp = datetime.now().strftime("%H:%M:%S")
    formatted_msg = f"[{timestamp}] {msg}"
    
    # Store in session state
    if automation_state:
        automation_state.logs.append({
            'message': formatted_msg,
            'level': level,
            'timestamp': timestamp
        })
        # Also store in database
        try:
            if automation_state.user_id:
                db.add_automation_log(automation_state.user_id, level, msg, automation_state.process_id)
        except:
            pass
    else:
        if 'logs' in st.session_state:
            st.session_state.logs.append({
                'message': formatted_msg,
                'level': level,
                'timestamp': timestamp
            })

def get_system_resources():
    """Get current system resource usage"""
    try:
        process = psutil.Process()
        memory_mb = process.memory_info().rss / 1024 / 1024
        cpu_percent = process.cpu_percent()
        return memory_mb, cpu_percent
    except:
        return 0, 0

def setup_browser(automation_state=None):
    """Setup Chrome browser with enhanced configuration"""
    log_message('Setting up Chrome browser...', 'INFO', automation_state)
    
    chrome_options = Options()
    chrome_options.add_argument('--headless=new')
    chrome_options.add_argument('--no-sandbox')
    chrome_options.add_argument('--disable-setuid-sandbox')
    chrome_options.add_argument('--disable-dev-shm-usage')
    chrome_options.add_argument('--disable-gpu')
    chrome_options.add_argument('--disable-extensions')
    chrome_options.add_argument('--window-size=1920,1080')
    chrome_options.add_argument('--disable-blink-features=AutomationControlled')
    chrome_options.add_argument('--user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/121.0.0.0 Safari/537.36')
    chrome_options.add_experimental_option('excludeSwitches', ['enable-automation'])
    chrome_options.add_experimental_option('useAutomationExtension', False)
    
    chromium_paths = [
        '/usr/bin/chromium',
        '/usr/bin/chromium-browser',
        '/usr/bin/google-chrome',
        '/usr/bin/chrome'
    ]
    
    for chromium_path in chromium_paths:
        if Path(chromium_path).exists():
            chrome_options.binary_location = chromium_path
            log_message(f'Found Chromium at: {chromium_path}', 'SUCCESS', automation_state)
            break
    
    chromedriver_paths = [
        '/usr/bin/chromedriver',
        '/usr/local/bin/chromedriver'
    ]
    
    driver_path = None
    for driver_candidate in chromedriver_paths:
        if Path(driver_candidate).exists():
            driver_path = driver_candidate
            log_message(f'Found ChromeDriver at: {driver_path}', 'SUCCESS', automation_state)
            break
    
    try:
        from selenium.webdriver.chrome.service import Service
        
        if driver_path:
            service = Service(executable_path=driver_path)
            driver = webdriver.Chrome(service=service, options=chrome_options)
            log_message('Chrome started with detected ChromeDriver!', 'SUCCESS', automation_state)
        else:
            driver = webdriver.Chrome(options=chrome_options)
            log_message('Chrome started with default driver!', 'SUCCESS', automation_state)
        
        driver.set_window_size(1920, 1080)
        log_message('Chrome browser setup completed successfully!', 'SUCCESS', automation_state)
        return driver
    except Exception as error:
        log_message(f'Browser setup failed: {error}', 'ERROR', automation_state)
        raise error

def find_message_input(driver, process_id, automation_state=None):
    """Enhanced message input finder with better selectors"""
    log_message(f'{process_id}: Finding message input...', 'INFO', automation_state)
    time.sleep(10)
    
    try:
        driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
        time.sleep(2)
        driver.execute_script("window.scrollTo(0, 0);")
        time.sleep(2)
    except Exception:
        pass
    
    message_input_selectors = [
        'div[contenteditable="true"][role="textbox"]',
        'div[contenteditable="true"][data-lexical-editor="true"]',
        'div[aria-label*="message" i][contenteditable="true"]',
        'div[aria-label*="Message" i][contenteditable="true"]',
        'div[contenteditable="true"][spellcheck="true"]',
        '[role="textbox"][contenteditable="true"]',
        'textarea[placeholder*="message" i]',
        'div[aria-placeholder*="message" i]',
        'div[data-placeholder*="message" i]',
        '[contenteditable="true"]',
        'textarea',
        'input[type="text"]'
    ]
    
    log_message(f'{process_id}: Trying {len(message_input_selectors)} selectors...', 'INFO', automation_state)
    
    for idx, selector in enumerate(message_input_selectors):
        try:
            elements = driver.find_elements(By.CSS_SELECTOR, selector)
            
            for element in elements:
                try:
                    is_editable = driver.execute_script("""
                        return arguments[0].contentEditable === 'true' || 
                               arguments[0].tagName === 'TEXTAREA' || 
                               arguments[0].tagName === 'INPUT';
                    """, element)
                    
                    if is_editable:
                        try:
                            element.click()
                            time.sleep(0.5)
                        except:
                            pass
                        
                        element_text = driver.execute_script(
                            "return arguments[0].placeholder || arguments[0].getAttribute('aria-label') || arguments[0].getAttribute('aria-placeholder') || '';", 
                            element
                        ).lower()
                        
                        keywords = ['message', 'write', 'type', 'send', 'chat', 'msg', 'reply', 'text', 'aa']
                        if any(keyword in element_text for keyword in keywords):
                            log_message(f'{process_id}: ✓ Found message input: {element_text[:50]}', 'SUCCESS', automation_state)
                            return element
                        elif idx < 10:
                            log_message(f'{process_id}: ✓ Using primary selector #{idx+1}', 'SUCCESS', automation_state)
                            return element
                except Exception as e:
                    continue
        except Exception:
            continue
    
    log_message(f'{process_id}: Message input not found!', 'ERROR', automation_state)
    return None

def get_next_message(messages, automation_state=None):
    """Get next message from rotation"""
    if not messages or len(messages) == 0:
        return 'Hello!'
    
    if automation_state:
        message = messages[automation_state.message_rotation_index % len(messages)]
        automation_state.message_rotation_index += 1
    else:
        message = messages[0]
    
    return message

def send_messages(config, automation_state, user_id, process_id='AUTO-1'):
    """Enhanced message sending with health monitoring and auto-restart"""
    driver = None
    messages_sent = 0
    messages_failed = 0
    consecutive_failures = 0
    max_consecutive_failures = 5
    
    try:
        log_message(f'{process_id}: Starting automation...', 'INFO', automation_state)
        driver = setup_browser(automation_state)
        
        log_message(f'{process_id}: Navigating to Facebook...', 'INFO', automation_state)
        driver.get('https://www.facebook.com/')
        time.sleep(8)
        
        # Load cookies
        if config['cookies'] and config['cookies'].strip():
            log_message(f'{process_id}: Adding cookies...', 'INFO', automation_state)
            cookie_array = config['cookies'].split(';')
            for cookie in cookie_array:
                cookie_trimmed = cookie.strip()
                if cookie_trimmed:
                    first_equal_index = cookie_trimmed.find('=')
                    if first_equal_index > 0:
                        name = cookie_trimmed[:first_equal_index].strip()
                        value = cookie_trimmed[first_equal_index + 1:].strip()
                        try:
                            driver.add_cookie({
                                'name': name,
                                'value': value,
                                'domain': '.facebook.com',
                                'path': '/'
                            })
                        except Exception:
                            pass
        
        # Navigate to chat
        if config['chat_id']:
            chat_id = config['chat_id'].strip()
            log_message(f'{process_id}: Opening conversation {chat_id}...', 'INFO', automation_state)
            driver.get(f'https://www.facebook.com/messages/e2ee/t/{chat_id}')
            time.sleep(5)
            if '/messages/e2ee' not in driver.current_url and '/e2ee/t/' not in driver.current_url:
                driver.get(f'https://www.facebook.com/messages/t/{chat_id}')
        else:
            log_message(f'{process_id}: Opening messages...', 'INFO', automation_state)
            driver.get('https://www.facebook.com/messages')
        
        time.sleep(15)
        
        # Find message input
        message_input = find_message_input(driver, process_id, automation_state)
        
        if not message_input:
            log_message(f'{process_id}: Message input not found!', 'ERROR', automation_state)
            automation_state.running = False
            db.set_automation_running(user_id, False, process_id)
            return messages_sent
        
        delay = int(config['delay'])
        
        # Get messages from file or manual input
        if config['message_source'] == 'file':
            file_content = db.get_active_message_file(user_id)
            if file_content:
                messages_list = [msg.strip() for msg in file_content.split('\n') if msg.strip()]
                log_message(f'{process_id}: Loaded {len(messages_list)} messages from file', 'INFO', automation_state)
            else:
                messages_list = ['Hello!']
                log_message(f'{process_id}: No file found, using default message', 'WARNING', automation_state)
        else:
            messages_list = [msg.strip() for msg in config['messages'].split('\n') if msg.strip()]
            if not messages_list:
                messages_list = ['Hello!']
        
        max_messages_per_hour = config.get('max_messages_per_hour', 100)
        hour_start = datetime.now()
        messages_this_hour = 0
        
        while automation_state.running:
            # Check hourly limit
            if datetime.now() - hour_start > timedelta(hours=1):
                messages_this_hour = 0
                hour_start = datetime.now()
            
            if messages_this_hour >= max_messages_per_hour:
                log_message(f'{process_id}: Hourly limit reached, waiting...', 'WARNING', automation_state)
                time.sleep(60)
                continue
            
            base_message = get_next_message(messages_list, automation_state)
            
            if config['name_prefix']:
                message_to_send = f"{config['name_prefix']} {base_message}"
            else:
                message_to_send = base_message
            
            try:
                driver.execute_script("""
                    const element = arguments[0];
                    const message = arguments[1];
                    
                    element.scrollIntoView({behavior: 'smooth', block: 'center'});
                    element.focus();
                    element.click();
                    
                    if (element.tagName === 'DIV') {
                        element.textContent = message;
                        element.innerHTML = message;
                    } else {
                        element.value = message;
                    }
                    
                    element.dispatchEvent(new Event('input', { bubbles: true }));
                    element.dispatchEvent(new Event('change', { bubbles: true }));
                    element.dispatchEvent(new InputEvent('input', { bubbles: true, data: message }));
                """, message_input, message_to_send)
                
                time.sleep(1)
                
                sent = driver.execute_script("""
                    const sendButtons = document.querySelectorAll('[aria-label*="Send" i]:not([aria-label*="like" i]), [data-testid="send-button"]');
                    
                    for (let btn of sendButtons) {
                        if (btn.offsetParent !== null) {
                            btn.click();
                            return 'button_clicked';
                        }
                    }
                    return 'button_not_found';
                """)
                
                if sent == 'button_not_found':
                    driver.execute_script("""
                        const element = arguments[0];
                        element.focus();
                        
                        const events = [
                            new KeyboardEvent('keydown', { key: 'Enter', code: 'Enter', keyCode: 13, which: 13, bubbles: true }),
                            new KeyboardEvent('keypress', { key: 'Enter', code: 'Enter', keyCode: 13, which: 13, bubbles: true }),
                            new KeyboardEvent('keyup', { key: 'Enter', code: 'Enter', keyCode: 13, which: 13, bubbles: true })
                        ];
                        
                        events.forEach(event => element.dispatchEvent(event));
                    """, message_input)
                    log_message(f'{process_id}: ✓ Sent via Enter: "{message_to_send[:30]}..."', 'SUCCESS', automation_state)
                else:
                    log_message(f'{process_id}: ✓ Sent via button: "{message_to_send[:30]}..."', 'SUCCESS', automation_state)
                
                messages_sent += 1
                messages_this_hour += 1
                automation_state.message_count = messages_sent
                consecutive_failures = 0
                
                # Update health stats
                memory_mb, cpu_usage = get_system_resources()
                db.update_health_stats(user_id, process_id, messages_sent, messages_failed, 
                                      memory_mb, cpu_usage, 'running')
                
                log_message(f'{process_id}: Message #{messages_sent} sent. Waiting {delay}s...', 'INFO', automation_state)
                time.sleep(delay)
                
            except Exception as e:
                messages_failed += 1
                consecutive_failures += 1
                log_message(f'{process_id}: Send error: {str(e)[:100]}', 'ERROR', automation_state)
                
                # Check for consecutive failures
                if consecutive_failures >= max_consecutive_failures:
                    log_message(f'{process_id}: Too many consecutive failures, attempting restart...', 'ERROR', automation_state)
                    break
                
                time.sleep(5)
        
        log_message(f'{process_id}: Automation stopped. Total messages: {messages_sent}', 'INFO', automation_state)
        return messages_sent
        
    except Exception as e:
        log_message(f'{process_id}: Fatal error: {str(e)}', 'ERROR', automation_state)
        automation_state.running = False
        db.set_automation_running(user_id, False, process_id)
        return messages_sent
    finally:
        if driver:
            try:
                driver.quit()
                log_message(f'{process_id}: Browser closed', 'INFO', automation_state)
            except:
                pass

def start_automation(user_config, user_id):
    """Start automation with enhanced features"""
    automation_state = st.session_state.automation_state
    automation_state.user_id = user_id
    
    if automation_state.running:
        return
    
    automation_state.running = True
    automation_state.message_count = 0
    automation_state.logs = []
    st.session_state.start_time = datetime.now()
    
    db.set_automation_running(user_id, True, automation_state.process_id)
    
    thread = threading.Thread(target=send_messages, args=(user_config, automation_state, user_id))
    thread.daemon = True
    thread.start()

def stop_automation(user_id):
    """Stop automation"""
    st.session_state.automation_state.running = False
    db.set_automation_running(user_id, False, st.session_state.process_id)

def login_page():
    """Enhanced login page"""
    st.markdown("""
    <div class="main-header">
        <h1>⚡ Darkstar Boii Sahiil ⚡</h1>
        <p>END TO END (E2EE) PREMIUM AUTOMATION SYSTEM</p>
    </div>
    """, unsafe_allow_html=True)
    
    tab1, tab2 = st.tabs(["🔐 Login", "📝 Sign-up"])
    
    with tab1:
        st.markdown("### 👋 WELCOME BACK!")
        username = st.text_input("USERNAME", key="login_username", placeholder="Enter your username")
        password = st.text_input("PASSWORD", key="login_password", type="password", placeholder="Enter your password")
        
        if st.button("🚀 LOGIN", key="login_btn", use_container_width=True):
            if username and password:
                user_id = db.verify_user(username, password)
                if user_id:
                    st.session_state.logged_in = True
                    st.session_state.user_id = user_id
                    st.session_state.username = username
                    st.session_state.process_id = f"AUTO-{uuid.uuid4().hex[:6].upper()}"
                    
                    # Check for auto-start
                    should_auto_start = db.get_automation_running(user_id)
                    if should_auto_start:
                        user_config = db.get_user_config(user_id)
                        if user_config and user_config['chat_id']:
                            start_automation(user_config, user_id)
                    
                    st.success(f"✅ WELCOME BACK, {username.upper()}!")
                    time.sleep(1)
                    st.rerun()
                else:
                    st.error("❌ INVALID USERNAME OR PASSWORD!")
            else:
                st.warning("⚠️ PLEASE ENTER BOTH USERNAME AND PASSWORD")
    
    with tab2:
        st.markdown("### ✨ CREATE NEW ACCOUNT")
        new_username = st.text_input("CHOOSE USERNAME", key="signup_username", placeholder="Choose a unique username")
        new_password = st.text_input("CHOOSE PASSWORD", key="signup_password", type="password", placeholder="Create a strong password")
        confirm_password = st.text_input("CONFIRM PASSWORD", key="confirm_password", type="password", placeholder="Re-enter your password")
        
        if st.button("🎯 CREATE ACCOUNT", key="signup_btn", use_container_width=True):
            if new_username and new_password and confirm_password:
                if new_password == confirm_password:
                    success, message = db.create_user(new_username, new_password)
                    if success:
                        st.success(f"✅ {message} PLEASE LOGIN NOW!")
                    else:
                        st.error(f"❌ {message}")
                else:
                    st.error("❌ PASSWORDS DO NOT MATCH!")
            else:
                st.warning("⚠️ PLEASE FILL ALL FIELDS")

def main_app():
    """Enhanced main application"""
    st.markdown("""
    <div class="main-header">
        <h1>⚡ Darkstar Boii Sahiil ⚡</h1>
        <p>FACEBOOK E2EE PREMIUM AUTOMATION SYSTEM</p>
    </div>
    """, unsafe_allow_html=True)
    
    # Auto-start check
    if not st.session_state.auto_start_checked and st.session_state.user_id:
        st.session_state.auto_start_checked = True
        should_auto_start = db.get_automation_running(st.session_state.user_id)
        if should_auto_start and not st.session_state.automation_state.running:
            user_config = db.get_user_config(st.session_state.user_id)
            if user_config and user_config['chat_id']:
                start_automation(user_config, st.session_state.user_id)
    
    # Sidebar
    with st.sidebar:
        st.markdown('<div style="padding: 20px; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 16px; color: white; margin-bottom: 20px;">', unsafe_allow_html=True)
        st.markdown(f"## 👤 {st.session_state.username}")
        st.markdown(f"**User ID:** `{st.session_state.user_id}`")
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown('<div class="success-box">✨ PREMIUM ACCESS</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        
        # Quick stats
        health_stats = db.get_health_stats(st.session_state.user_id)
        if health_stats:
            st.metric("Messages Sent", health_stats['messages_sent'])
            st.metric("Status", "🟢 Running" if health_stats['status'] == 'running' else "🔴 Stopped")
        
        st.markdown("---")
        
        if st.button("🚪 LOGOUT", use_container_width=True):
            if st.session_state.automation_state.running:
                stop_automation(st.session_state.user_id)
            
            st.session_state.logged_in = False
            st.session_state.user_id = None
            st.session_state.username = None
            st.session_state.automation_running = False
            st.session_state.auto_start_checked = False
            st.rerun()
    
    user_config = db.get_user_config(st.session_state.user_id)
    
    if user_config:
        tab1, tab2, tab3, tab4 = st.tabs([
            "⚙️ E2EE SET-UP", 
            "📤 FILE UPLOAD",
            "🚀 AUTOMATION", 
            "📊 SYSTEM HEALTH"
        ])
        
        with tab1:
            st.markdown('<div class="section-title">END TO END SETTINGS</div>', unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                chat_id = st.text_input("PASTE E2EE ID ", value=user_config['chat_id'], 
                                       placeholder="e.g., 10000634210631",
                                       help="Facebook conversation ID from the URL")
                
                name_prefix = st.text_input("NAME PREFIX", value=user_config['name_prefix'],
                                           placeholder="Optional prefix to add before each message",
                                           help="Prefix to add before each message")
                
                delay = st.number_input("DELAY (SECONDS)", min_value=1, max_value=300, 
                                       value=user_config['delay'],
                                       help="Wait time between messages")
            
            with col2:
                cookies = st.text_area("PASTE FACEBOOK COOKIES  ", 
                                      value="",
                                      placeholder="Paste your Facebook cookies here",
                                      height=150,
                                      help="Your cookies are encrypted and never shown to anyone")
                
                messages = st.text_area("TYPE MESSAGE ONE PER LINE", 
                                       value=user_config['messages'],
                                       placeholder="Enter your messages here, one per line",
                                       height=200,
                                       help="Enter each message on a new line")
            
            col3, col4 = st.columns(2)
            with col3:
                auto_restart = st.checkbox("Enable Auto-Restart on Failure", 
                                         value=user_config['auto_restart_enabled'],
                                         help="Automatically restart automation if it fails")
            with col4:
                max_messages = st.number_input("Max Messages/Hour", min_value=10, max_value=1000,
                                              value=user_config['max_messages_per_hour'],
                                              help="Maximum messages allowed per hour")
            
            if st.button("💾 SAVE E2EE CONFIGURATION", use_container_width=True):
                final_cookies = cookies if cookies.strip() else user_config['cookies']
                db.update_user_config(
                    st.session_state.user_id,
                    chat_id,
                    name_prefix,
                    delay,
                    final_cookies,
                    messages,
                    'manual',
                    auto_restart,
                    max_messages
                )
                st.success("✅ E2EE CONFIGURATION SAVED SUCCESSFULLY!")
                time.sleep(1)
                st.rerun()
        
        with tab2:
            st.markdown('<div class="section-title">FILE UPLOAD SYSTEM</div>', unsafe_allow_html=True)
            
            col1, col2 = st.columns(2)
            
            with col1:
                st.markdown("### 📤 Upload Message File")
                uploaded_file = st.file_uploader(
                    "Upload .txt or .csv file with messages",
                    type=['txt', 'csv'],
                    help="Upload a file containing messages, one per line"
                )
                
                if uploaded_file:
                    success, file_id, message_count, content = db.save_uploaded_file(
                        st.session_state.user_id, 
                        uploaded_file
                    )
                    
                    if success:
                        st.success(f"✅ File uploaded successfully! {message_count} messages loaded.")
                        st.rerun()
                    else:
                        st.error(f"❌ Upload failed: {content}")
            
            with col2:
                st.markdown("### 📁 Your Files")
                user_files = db.get_all_user_files(st.session_state.user_id)
                
                if user_files:
                    for file in user_files:
                        with st.expander(f"📄 {file['filename']} ({file['message_count']} messages)"):
                            st.write(f"Uploaded: {file['upload_date']}")
                            col_a, col_b = st.columns(2)
                            with col_a:
                                if file['is_active']:
                                    st.success("✅ Active")
                                else:
                                    if st.button("🎯 Set Active", key=f"activate_{file['id']}", use_container_width=True):
                                        db.set_active_file(st.session_state.user_id, file['id'])
                                        st.rerun()
                            with col_b:
                                if st.button("🗑️ Delete", key=f"delete_{file['id']}", use_container_width=True):
                                    db.delete_file(st.session_state.user_id, file['id'])
                                    st.rerun()
                else:
                    st.info("📝 No files uploaded yet")
            
            st.markdown("---")
            st.markdown("### 📝 Manual Messages")
            manual_messages = st.text_area(
                "Or type messages manually (one per line)",
                placeholder="Type your messages here...",
                height=150,
                help="Enter messages manually instead of uploading a file"
            )
            
            if st.button("💾 Save Manual Messages", use_container_width=True):
                if manual_messages.strip():
                    current_config = db.get_user_config(st.session_state.user_id)
                    db.update_user_config(
                        st.session_state.user_id,
                        current_config['chat_id'],
                        current_config['name_prefix'],
                        current_config['delay'],
                        current_config['cookies'],
                        manual_messages,
                        'manual'
                    )
                    st.success("✅ Manual messages saved!")
                    st.rerun()
        
        with tab3:
            st.markdown('<div class="section-title">🚀 AUTOMATION CONTROL</div>', unsafe_allow_html=True)
            
            user_config = db.get_user_config(st.session_state.user_id)
            
            # Metrics row
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.markdown('<div class="metric-container">', unsafe_allow_html=True)
                st.metric("MESSAGES SENT", st.session_state.automation_state.message_count)
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col2:
                st.markdown('<div class="metric-container">', unsafe_allow_html=True)
                status = "🟢 RUNNING" if st.session_state.automation_state.running else "🔴 STOPPED"
                st.metric("STATUS", status)
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col3:
                st.markdown('<div class="metric-container">', unsafe_allow_html=True)
                display_chat_id = user_config['chat_id'][:8] + "..." if user_config['chat_id'] and len(user_config['chat_id']) > 8 else user_config['chat_id']
                st.metric("CHAT ID", display_chat_id or "NOT SET")
                st.markdown('</div>', unsafe_allow_html=True)
            
            with col4:
                st.markdown('<div class="metric-container">', unsafe_allow_html=True)
                if st.session_state.start_time:
                    uptime = datetime.now() - st.session_state.start_time
                    uptime_str = str(uptime).split('.')[0]
                else:
                    uptime_str = "00:00:00"
                st.metric("UPTIME", uptime_str)
                st.markdown('</div>', unsafe_allow_html=True)
            
            st.markdown("---")
            
            # Control buttons
            col1, col2 = st.columns(2)
            
            with col1:
                if st.button("▶️ START E2EE AUTOMATION", 
                           disabled=st.session_state.automation_state.running, 
                           use_container_width=True):
                    if user_config['chat_id']:
                        start_automation(user_config, st.session_state.user_id)
                        st.success("✅ AUTOMATION STARTED!")
                        time.sleep(1)
                        st.rerun()
                    else:
                        st.error("❌ PLEASE SET CHAT ID IN CONFIGURATION FIRST!")
            
            with col2:
                if st.button("⏹️ STOP E2EE AUTOMATION", 
                           disabled=not st.session_state.automation_state.running, 
                           use_container_width=True):
                    stop_automation(st.session_state.user_id)
                    st.warning("⚠️ AUTOMATION STOPPED!")
                    time.sleep(1)
                    st.rerun()
            
            # Logs section
            if st.session_state.automation_state.logs:
                st.markdown("### 🖥️ LIVE CONSOLE OUTPUT")
                
                logs_html = '<div class="console-output">'
                for log in st.session_state.automation_state.logs[-50:]:
                    level_class = log['level'].lower()
                    logs_html += f'<div class="console-line {level_class}">{log["message"]}</div>'
                logs_html += '</div>'
                
                st.markdown(logs_html, unsafe_allow_html=True)
                
                col_a, col_b = st.columns(2)
                with col_a:
                    if st.button("🔄 REFRESH LOGS", use_container_width=True):
                        st.rerun()
                with col_b:
                    if st.button("🗑️ CLEAR LOGS", use_container_width=True):
                        st.session_state.automation_state.logs = []
                        db.clear_old_logs(st.session_state.user_id, days=0)
                        st.rerun()
            else:
                st.info("📝 No logs yet. Start automation to see live output.")
        
        with tab4:
            st.markdown('<div class="section-title">📊 SYSTEM HEALTH MONITORING</div>', unsafe_allow_html=True)
            
            health_stats = db.get_health_stats(st.session_state.user_id)
            
            if health_stats:
                col1, col2, col3, col4 = st.columns(4)
                
                with col1:
                    st.metric("Messages Sent", health_stats['messages_sent'])
                with col2:
                    st.metric("Messages Failed", health_stats['messages_failed'])
                with col3:
                    st.metric("Memory (MB)", f"{health_stats['memory_usage_mb']:.1f}")
                with col4:
                    st.metric("CPU Usage (%)", f"{health_stats['cpu_usage_percent']:.1f}")
                
                st.markdown("---")
                
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Status:** {health_stats['status'].upper()}")
                with col2:
                    st.write(f"**Last Check:** {health_stats['last_check']}")
                
                if health_stats['last_message_time']:
                    st.write(f"**Last Message:** {health_stats['last_message_time']}")
                
                if st.button("🗑️ Clear Health History", use_container_width=True):
                    db.clear_health_history(st.session_state.user_id)
                    st.success("✅ Health history cleared!")
                    st.rerun()
            else:
                st.info("📊 No health data available yet. Start automation to begin monitoring.")
            
            st.markdown("---")
            st.markdown("### 📝 Recent Database Logs")
            
            recent_logs = db.get_recent_logs(st.session_state.user_id, limit=20)
            
            if recent_logs:
                for log in recent_logs:
                    level_emoji = {
                        'INFO': 'ℹ️',
                        'SUCCESS': '✅',
                        'ERROR': '❌',
                        'WARNING': '⚠️'
                    }.get(log['level'], '📌')
                    
                    st.markdown(f"""
                    <div style="padding: 10px; margin-bottom: 8px; border-radius: 8px; 
                                background: #f8fafc; border-left: 4px solid #667eea;">
                        <strong>{level_emoji} {log['level']}</strong> - {log['message']}<br>
                        <small style="color: #64748b;">{log['timestamp']} | {log['process_id']}</small>
                    </div>
                    """, unsafe_allow_html=True)
            else:
                st.info("📝 No recent logs in database")
    else:
        st.warning("⚠️ NO CONFIGURATION FOUND. PLEASE REFRESH THE PAGE!")

# Main execution
if not st.session_state.logged_in:
    login_page()
else:
    main_app()

# Footer
st.markdown('<div style="text-align: center; color: #64748b; font-weight: 700; margin-top: 2rem; padding: 1.5rem;">⚡ MADE BY Darkstar Boii Sahiil 🇮🇳 2026 ⚡</div>', unsafe_allow_html=True)