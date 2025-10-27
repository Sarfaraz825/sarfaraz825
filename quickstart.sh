#!/bin/bash

# YouTube Automation AI Agent - Quick Start Script

echo "=========================================="
echo "YouTube Automation AI Agent - Quick Start"
echo "=========================================="
echo ""

# Check Python installation
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.8 or higher."
    exit 1
fi

echo "✓ Python 3 found: $(python3 --version)"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv venv

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate

# Install dependencies
echo "Installing dependencies..."
pip install -r requirements.txt

echo ""
echo "=========================================="
echo "Setup Complete!"
echo "=========================================="
echo ""
echo "Next steps:"
echo "1. Copy .env.example to .env"
echo "   cp .env.example .env"
echo ""
echo "2. Edit .env and add your API keys"
echo "   nano .env"
echo ""
echo "3. Configure config.yaml for your channel"
echo "   nano config.yaml"
echo ""
echo "4. Validate configuration"
echo "   python3 main.py config --validate"
echo ""
echo "5. Generate your first video ideas"
echo "   python3 main.py ideas --count 10"
echo ""
echo "For detailed documentation, see:"
echo "- SETUP.md (Setup guide)"
echo "- README_YOUTUBE_AGENT.md (Full documentation)"
echo ""
echo "Happy automating! 🚀"
