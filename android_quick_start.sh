#!/bin/bash
# Quick start script for running Perfume Ad AI Agent on Android (Termux)

echo "🌸 Perfume Ad AI Agent - Android Quick Start"
echo "============================================"
echo ""

# Check if Python is installed
if ! command -v python &> /dev/null; then
    echo "📦 Python not found. Installing..."
    pkg update && pkg upgrade
    pkg install python
else
    echo "✅ Python is already installed"
fi

# Check if pip is available
if ! command -v pip &> /dev/null; then
    echo "📦 Installing pip..."
    python -m ensurepip --upgrade
fi

# Install dependencies
echo ""
echo "📦 Installing dependencies..."
pip install --upgrade pip
pip install -r requirements.txt

# Check if .env exists
if [ ! -f .env ]; then
    echo ""
    echo "⚠️  Warning: .env file not found!"
    echo "Creating .env from example..."
    cp .env.example .env
    echo "✅ Created .env file"
    echo ""
    echo "⚠️  IMPORTANT: Edit .env file with your API keys before running!"
    echo "   Required: OPENAI_API_KEY, INSTAGRAM_ACCESS_TOKEN, INSTAGRAM_BUSINESS_ACCOUNT_ID"
fi

# Ask which mode to run
echo ""
echo "🎮 Choose run mode:"
echo "  1) Streamlit Web App (Recommended - Mobile-friendly)"
echo "  2) CLI Mode (Command line)"
echo "  3) Exit"
echo ""
read -p "Enter choice (1-3): " choice

case $choice in
    1)
        echo ""
        echo "🚀 Starting Streamlit Web App..."
        echo "   Open your browser and go to: http://localhost:8501"
        echo ""
        streamlit run streamlit_app.py --server.address=0.0.0.0
        ;;
    2)
        echo ""
        echo "🚀 Running in CLI mode..."
        python main.py "$@"
        ;;
    3)
        echo "👋 Goodbye!"
        exit 0
        ;;
    *)
        echo "❌ Invalid choice. Exiting."
        exit 1
        ;;
esac
