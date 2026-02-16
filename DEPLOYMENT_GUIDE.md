# 🚀 Darkstar E2EE Premium - Deployment Guide

**Developer:** Darkstar Boii Sahiil  
**Version:** 2.0 Premium

---

## 📋 Table of Contents
1. [System Requirements](#system-requirements)
2. [Installation Steps](#installation-steps)
3. [Configuration](#configuration)
4. [Running the Application](#running-the-application)
5. [Production Deployment](#production-deployment)
6. [Monitoring & Maintenance](#monitoring--maintenance)
7. [Troubleshooting](#troubleshooting)

---

## 🔧 System Requirements

### Minimum Requirements
- **OS**: Linux (Debian 11+, Ubuntu 20.04+)
- **Python**: 3.11 or higher
- **RAM**: 2GB
- **Storage**: 500MB
- **CPU**: 2 cores

### Recommended Requirements
- **OS**: Linux (Debian 12+, Ubuntu 22.04+)
- **Python**: 3.11+
- **RAM**: 4GB+
- **Storage**: 1GB+
- **CPU**: 4 cores

---

## 📦 Installation Steps

### Step 1: Clone or Download Files
```bash
# Navigate to your workspace
cd /workspace

# Ensure all files are present:
# - streamlit.py
# - database.py
# - requirements_Version2.txt
# - packages_Version2.txt
# - setup.sh
# - start.sh
# - README.md
```

### Step 2: Run Setup Script
```bash
# Make setup script executable
chmod +x setup.sh

# Run setup
./setup.sh
```

### Step 3: Verify Installation
```bash
# Activate virtual environment
source venv/bin/activate

# Check Python version
python --version  # Should be 3.11+

# Check installed packages
pip list | grep -E "streamlit|selenium|psutil|cryptography"

# Verify directories exist
ls -la uploads logs
```

---

## ⚙️ Configuration

### Environment Variables (Optional)
Create a `.env` file for custom configuration:

```bash
# Streamlit Configuration
STREAMLIT_SERVER_PORT=8501
STREAMLIT_SERVER_ADDRESS=0.0.0.0
STREAMLIT_LOGGER_LEVEL=info

# Application Settings
MAX_USERS=100
DEFAULT_DELAY=30
MAX_MESSAGES_PER_HOUR=100

# Database Settings
DB_PATH=users.db
LOG_RETENTION_DAYS=7
```

### Streamlit Configuration (Optional)
Create `.streamlit/config.toml`:

```toml
[server]
port = 8501
address = "0.0.0.0"
headless = true
enableCORS = false
enableXsrfProtection = true

[client]
showErrorDetails = true
maxUploadSize = 200

[logger]
level = "info"
```

---

## 🚀 Running the Application

### Development Mode
```bash
# Using start script
./start.sh

# Or manually
source venv/bin/activate
streamlit run streamlit.py
```

### Production Mode
```bash
# Run with production settings
source venv/bin/activate
streamlit run streamlit.py --server.port 8501 --server.address 0.0.0.0 --server.headless true
```

### Access the Application
- **Local**: http://localhost:8501
- **Network**: http://YOUR_SERVER_IP:8501

---

## 🌐 Production Deployment

### Option 1: Using Systemd Service
Create `/etc/systemd/system/darkstar-e2ee.service`:

```ini
[Unit]
Description=Darkstar E2EE Premium Automation System
After=network.target

[Service]
Type=simple
User=your_username
WorkingDirectory=/workspace
Environment="PATH=/workspace/venv/bin"
ExecStart=/workspace/venv/bin/streamlit run streamlit.py --server.port 8501 --server.address 0.0.0.0 --server.headless true
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

Enable and start service:
```bash
sudo systemctl daemon-reload
sudo systemctl enable darkstar-e2ee
sudo systemctl start darkstar-e2ee
sudo systemctl status darkstar-e2ee
```

### Option 2: Using Nginx Reverse Proxy
Install Nginx:
```bash
sudo apt-get install nginx
```

Create `/etc/nginx/sites-available/darkstar-e2ee`:
```nginx
server {
    listen 80;
    server_name your-domain.com;

    location / {
        proxy_pass http://localhost:8501;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_read_timeout 86400;
    }
}
```

Enable site:
```bash
sudo ln -s /etc/nginx/sites-available/darkstar-e2ee /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
```

### Option 3: Using Docker (Optional)
Create `Dockerfile`:
```dockerfile
FROM python:3.11-slim

# Install system dependencies
RUN apt-get update && apt-get install -y \
    chromium chromium-driver \
    build-essential libssl-dev libffi-dev \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

# Copy files
COPY streamlit.py database.py requirements_Version2.txt ./

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements_Version2.txt

# Create directories
RUN mkdir -p uploads logs

# Expose port
EXPOSE 8501

# Run application
CMD ["streamlit", "run", "streamlit.py", "--server.port=8501", "--server.address=0.0.0.0"]
```

Build and run:
```bash
docker build -t darkstar-e2ee .
docker run -d -p 8501:8501 -v $(pwd)/uploads:/app/uploads -v $(pwd)/logs:/app/logs darkstar-e2ee
```

---

## 📊 Monitoring & Maintenance

### Log Monitoring
```bash
# View application logs
tail -f logs/automation_*.log

# View systemd service logs
sudo journalctl -u darkstar-e2ee -f

# View nginx logs
sudo tail -f /var/log/nginx/access.log
sudo tail -f /var/log/nginx/error.log
```

### Database Maintenance
```bash
# Backup database
cp users.db users.db.backup.$(date +%Y%m%d)

# Clear old logs (keeps last 7 days)
python -c "import database; database.clear_old_logs(user_id, days=7)"

# Check database size
du -sh users.db
```

### Performance Monitoring
```bash
# Check system resources
htop

# Check disk usage
df -h

# Check memory usage
free -m

# Check running processes
ps aux | grep streamlit
```

### Updates
```bash
# Stop service
sudo systemctl stop darkstar-e2ee

# Backup current version
cp streamlit.py streamlit.py.backup
cp database.py database.py.backup

# Update files
# (Replace with new files)

# Restart service
sudo systemctl start darkstar-e2ee
```

---

## 🔍 Troubleshooting

### Application Won't Start
```bash
# Check if port is already in use
sudo lsof -i :8501

# Kill process using the port
sudo kill -9 $(sudo lsof -t -i:8501)

# Check virtual environment
source venv/bin/activate
which streamlit
```

### Browser Automation Issues
```bash
# Check chromium installation
which chromium
chromium --version

# Check chromedriver
which chromedriver
chromedriver --version

# Test selenium
python -c "from selenium import webdriver; print('Selenium OK')"
```

### Database Issues
```bash
# Check database file
ls -la users.db

# Test database connection
python -c "import database; print('Database OK')"

# Reset database (WARNING: Deletes all data)
rm users.db
python -c "import database"
```

### File Upload Issues
```bash
# Check uploads directory
ls -la uploads/

# Check permissions
chmod 755 uploads

# Create sample file
echo "Test message" > uploads/test.txt
```

### Memory Issues
```bash
# Check memory usage
ps aux | grep streamlit | awk '{print $6}'

# Limit memory usage (in Streamlit config)
# maxMessageSize = 200

# Restart service
sudo systemctl restart darkstar-e2ee
```

---

## 🔒 Security Best Practices

1. **Firewall Configuration**
```bash
# Allow only necessary ports
sudo ufw allow 22/tcp    # SSH
sudo ufw allow 80/tcp    # HTTP
sudo ufw allow 443/tcp   # HTTPS
sudo ufw enable
```

2. **SSL/TLS Certificate**
```bash
# Install certbot
sudo apt-get install certbot python3-certbot-nginx

# Get certificate
sudo certbot --nginx -d your-domain.com

# Auto-renewal
sudo certbot renew --dry-run
```

3. **Regular Updates**
```bash
# Update system
sudo apt-get update && sudo apt-get upgrade -y

# Update Python packages
source venv/bin/activate
pip install --upgrade -r requirements_Version2.txt
```

4. **Backup Strategy**
```bash
# Create backup script
cat > backup.sh << 'EOF'
#!/bin/bash
BACKUP_DIR="/backup/darkstar-e2ee"
DATE=$(date +%Y%m%d_%H%M%S)
mkdir -p $BACKUP_DIR

# Backup database
cp users.db $BACKUP_DIR/users.db.$DATE

# Backup uploads
tar -czf $BACKUP_DIR/uploads.$DATE.tar.gz uploads/

# Keep last 7 days
find $BACKUP_DIR -type f -mtime +7 -delete
EOF

chmod +x backup.sh

# Add to crontab for daily backup
# 0 2 * * * /workspace/backup.sh
```

---

## 📞 Support

For issues or questions:
1. Check this deployment guide
2. Review troubleshooting section
3. Check application logs
4. Review README.md for common issues

---

## ✅ Deployment Checklist

- [ ] System requirements met
- [ ] All files downloaded/verified
- [ ] Setup script executed successfully
- [ ] Virtual environment created
- [ ] Python dependencies installed
- [ ] Directories created (uploads, logs)
- [ ] Application starts successfully
- [ ] Can access via browser
- [ ] User accounts can be created
- [ ] File upload works
- [ ] Automation works correctly
- [ ] System service configured (production)
- [ ] SSL/TLS enabled (production)
- [ ] Backup strategy in place
- [ ] Monitoring configured
- [ ] Firewall configured
- [ ] Documentation reviewed

---

**⚡ Deployment Complete - Your System is Ready! ⚡**