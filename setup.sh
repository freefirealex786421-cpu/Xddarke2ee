#!/bin/bash

# Darkstar E2EE Premium Automation System - Setup Script
# Developer: Darkstar Boii Sahiil

echo "⚡ Darkstar E2EE Premium - Installation Script ⚡"
echo "=============================================="
echo ""

# Update system
echo "📦 Updating system packages..."
sudo apt-get update -y

# Install system dependencies
echo "🔧 Installing system dependencies..."
sudo apt-get install -y chromium chromium-driver build-essential libssl-dev libffi-dev python3-dev pkg-config cargo rustc

# Create virtual environment
echo "🐍 Creating Python virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

# Upgrade pip
echo "📦 Upgrading pip..."
pip install --upgrade pip setuptools wheel

# Install Python dependencies
echo "📚 Installing Python dependencies..."
pip install -r requirements_Version2.txt

# Create necessary directories
echo "📁 Creating directories..."
mkdir -p uploads logs

# Set permissions
echo "🔐 Setting permissions..."
chmod +x setup.sh
chmod 755 uploads logs

echo ""
echo "✅ Installation completed successfully!"
echo ""
echo "🚀 To run the application:"
echo "   source venv/bin/activate"
echo "   streamlit run streamlit.py"
echo ""
echo "⚡ Made by Darkstar Boii Sahiil ⚡"