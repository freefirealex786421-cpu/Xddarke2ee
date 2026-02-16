# ⚡ Darkstar E2EE Premium Automation System ⚡

**Developer:** Darkstar Boii Sahiil  
**Version:** 2.0 Premium  
**Year:** 2026

---

## 🌟 Features

### ✅ Core Features
- **End-to-End Encryption (E2EE) Support**: Automate Facebook E2EE conversations
- **File Upload System**: Upload message files (.txt, .csv) for bulk messaging
- **Nonstop Running**: Advanced error recovery and auto-restart capabilities
- **Premium Modern UI**: Beautiful gradient design with glassmorphism effects
- **Real-time Monitoring**: Live console output and system health dashboard
- **Secure Storage**: Encrypted cookie storage with Fernet encryption
- **Multi-user Support**: User authentication and session management
- **Advanced Logging**: Database-backed logging with retention policies
- **System Health Monitoring**: CPU, memory, and performance tracking
- **Message Rotation**: Intelligent message rotation from files or manual input
- **Rate Limiting**: Configurable hourly message limits
- **Auto-Restart**: Automatic restart on consecutive failures

---

## 📋 Requirements

### System Requirements
- **OS**: Linux (Debian/Ubuntu recommended)
- **Python**: 3.11 or higher
- **RAM**: Minimum 2GB, Recommended 4GB+
- **Storage**: Minimum 500MB free space

### Python Dependencies
```
streamlit>=1.28.0
selenium==4.35.0
requests==2.32.5
cryptography>=41.0.0
psutil>=6.1.1
flask==3.1.2
flask-cors==6.0.1
```

### System Dependencies
```
chromium
chromium-driver
build-essential
libssl-dev
libffi-dev
python3-dev
pkg-config
cargo
rustc
```

---

## 🚀 Installation

### Quick Install (Linux)
```bash
# Download and run setup script
chmod +x setup.sh
./setup.sh

# Activate virtual environment
source venv/bin/activate

# Run the application
streamlit run streamlit.py
```

### Manual Install
```bash
# Update system
sudo apt-get update -y

# Install system dependencies
sudo apt-get install -y chromium chromium-driver build-essential libssl-dev libffi-dev python3-dev

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install Python dependencies
pip install -r requirements_Version2.txt

# Run the application
streamlit run streamlit.py
```

---

## 📖 Usage Guide

### 1. Create Account
1. Open the application in your browser
2. Click on "📝 Sign-up" tab
3. Choose a unique username and strong password
4. Click "🎯 CREATE ACCOUNT"

### 2. Login
1. Click on "🔐 Login" tab
2. Enter your username and password
3. Click "🚀 LOGIN"

### 3. Configure E2EE Settings
1. Go to "⚙️ E2EE SET-UP" tab
2. **E2EE ID**: Paste your Facebook conversation ID from URL
3. **Name Prefix**: Optional prefix to add before each message
4. **Delay**: Set delay between messages (in seconds)
5. **Cookies**: Paste your Facebook cookies (encrypted storage)
6. **Messages**: Type messages one per line OR upload a file
7. **Auto-Restart**: Enable/disable auto-restart on failure
8. **Max Messages/Hour**: Set hourly message limit
9. Click "💾 SAVE E2EE CONFIGURATION"

### 4. Upload Message File
1. Go to "📤 FILE UPLOAD" tab
2. Click "Browse files" to upload .txt or .csv file
3. File should contain one message per line
4. System will automatically count and load messages
5. Click "🎯 Set Active" to use the file
6. Alternatively, type messages manually in the text area

### 5. Start Automation
1. Go to "🚀 AUTOMATION" tab
2. Verify configuration is complete
3. Click "▶️ START E2EE AUTOMATION"
4. Monitor live console output
5. View real-time statistics (messages sent, uptime, etc.)
6. Click "⏹️ STOP E2EE AUTOMATION" to stop

### 6. Monitor System Health
1. Go to "📊 SYSTEM HEALTH" tab
2. View real-time metrics:
   - Messages Sent/Failed
   - Memory Usage (MB)
   - CPU Usage (%)
   - Status & Uptime
3. View database logs
4. Clear history if needed

---

## 🔧 Configuration Options

### Basic Settings
| Setting | Description | Default |
|---------|-------------|---------|
| E2EE ID | Facebook conversation ID | Required |
| Name Prefix | Prefix added to each message | None |
| Delay | Time between messages (seconds) | 30 |
| Auto-Restart | Restart on failure | Enabled |
| Max Messages/Hour | Hourly message limit | 100 |

### Advanced Settings
- **Message Source**: File upload or manual input
- **Encryption**: Fernet encryption for cookies
- **Logging**: Database-backed with retention
- **Health Monitoring**: Real-time system stats
- **Rate Limiting**: Configurable hourly limits

---

## 📁 File Structure

```
workspace/
├── streamlit.py              # Main application
├── database.py               # Database operations
├── requirements_Version2.txt # Python dependencies
├── packages_Version2.txt     # System dependencies
├── setup.sh                  # Installation script
├── README.md                 # Documentation
├── users.db                  # SQLite database (auto-created)
├── .encryption_key           # Encryption key (auto-created)
├── uploads/                  # Uploaded message files
│   └── user_id_*.txt
└── logs/                     # Application logs
    └── automation_*.log
```

---

## 🔒 Security Features

### Data Security
- **Password Hashing**: SHA-256 encryption
- **Cookie Encryption**: Fernet symmetric encryption
- **Session Management**: Secure user sessions
- **SQL Injection Protection**: Parameterized queries

### Privacy
- **No Data Sharing**: All data stored locally
- **Encrypted Storage**: Sensitive data encrypted
- **Auto-cleanup**: Old logs automatically removed
- **User Isolation**: Each user's data isolated

---

## 🐛 Troubleshooting

### Common Issues

**Issue: Browser not starting**
- Solution: Ensure chromium and chromedriver are installed
- Run: `sudo apt-get install chromium chromium-driver`

**Issue: Cookies not working**
- Solution: 
  - Verify cookies are in correct format
  - Check if cookies are expired
  - Re-export cookies from browser

**Issue: Automation stops frequently**
- Solution:
  - Increase delay between messages
  - Check internet connection
  - Verify E2EE ID is correct
  - Enable auto-restart

**Issue: High memory usage**
- Solution:
  - Clear old logs in database
  - Reduce console output retention
  - Monitor system health tab

**Issue: File upload not working**
- Solution:
  - Check file format (.txt or .csv)
  - Verify file permissions
  - Ensure uploads directory exists

---

## 📊 System Architecture

### Components
1. **Streamlit UI**: User interface with modern design
2. **Database Layer**: SQLite with encryption support
3. **Automation Engine**: Multi-threaded message sending
4. **Browser Controller**: Selenium WebDriver integration
5. **Health Monitor**: System resource tracking
6. **File Manager**: Upload and file handling
7. **Logging System**: Database-backed logging

### Data Flow
```
User Input → Streamlit UI → Database → Automation Engine
                                      ↓
                              Browser Controller
                                      ↓
                              Facebook E2EE
                                      ↓
                              Health Monitor → Database → UI
```

---

## 🎯 Best Practices

1. **Message Quality**: Use meaningful, varied messages
2. **Timing**: Set appropriate delay (30-60 seconds recommended)
3. **Rate Limiting**: Respect platform limits (100 messages/hour)
4. **Monitoring**: Regularly check system health tab
5. **Backup**: Keep copies of your message files
6. **Security**: Use strong passwords and keep them safe
7. **Cookies**: Refresh cookies periodically
8. **Logs**: Review logs for errors and optimization

---

## 🚀 Performance Tips

- Use file upload for large message lists
- Enable auto-restart for nonstop operation
- Monitor memory usage regularly
- Clear old logs periodically
- Use appropriate delay settings
- Optimize message content

---

## 📝 Changelog

### Version 2.0 Premium
- ✅ Added file upload system
- ✅ Enhanced modern UI with glassmorphism
- ✅ System health monitoring dashboard
- ✅ Advanced logging with database storage
- ✅ Auto-restart on failure
- ✅ Rate limiting (messages per hour)
- ✅ Real-time console output
- ✅ Multi-file message management
- ✅ Enhanced security features
- ✅ Mobile-responsive design

### Version 1.0
- Basic E2EE automation
- Manual message input
- Simple UI
- Cookie encryption

---

## 🤝 Support

For issues, questions, or suggestions:
- Check the troubleshooting section
- Review system health dashboard
- Check database logs
- Verify configuration settings

---

## ⚠️ Disclaimer

This tool is for educational and personal use only. Users are responsible for:
- Complying with Facebook's Terms of Service
- Respecting platform rate limits
- Using ethically and responsibly
- Securing their accounts and data

---

## 📜 License

Made by Darkstar Boii Sahiil  
© 2026 All Rights Reserved

---

## ⚡ Credits

**Developer**: Darkstar Boii Sahiil  
**Year**: 2026  
**Country**: India 🇮🇳

---

**⚡ POWERFUL AUTOMATION FOR E2EE CONVERSATIONS ⚡**