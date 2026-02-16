#!/bin/bash

# Darkstar E2EE Premium - Start Script
# Developer: Darkstar Boii Sahiil

echo "⚡ Starting Darkstar E2EE Premium Automation System ⚡"
echo "======================================================"
echo ""

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "❌ Virtual environment not found!"
    echo "📦 Please run ./setup.sh first"
    exit 1
fi

# Activate virtual environment
echo "✅ Activating virtual environment..."
source venv/bin/activate

# Check if streamlit is installed
if ! command -v streamlit &> /dev/null; then
    echo "❌ Streamlit not found!"
    echo "📦 Installing dependencies..."
    pip install -r requirements_Version2.txt
fi

# Check if directories exist
echo "📁 Checking directories..."
mkdir -p uploads logs

# Create sample messages file if not exists
if [ ! -f "uploads/sample_messages.txt" ]; then
    echo "📝 Creating sample messages file..."
    cat > uploads/sample_messages.txt << 'EOF'
Hello! How are you today?
Hope you're having a great day!
Just wanted to say hi!
What's new with you?
Sending some positive vibes!
Have a wonderful day ahead!
Keep smiling and stay happy!
Thinking of you!
Wishing you all the best!
Hope everything is going well!
EOF
fi

echo ""
echo "✅ Starting application..."
echo "🌐 Open your browser and go to: http://localhost:8501"
echo ""
echo "⚡ Made by Darkstar Boii Sahiil ⚡"
echo ""

# Start Streamlit
streamlit run streamlit.py --server.port 8501 --server.address 0.0.0.0