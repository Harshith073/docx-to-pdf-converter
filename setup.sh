#!/bin/bash

# Word to PDF Converter - Setup Script
# This script automates the installation process

echo "================================================"
echo "Word to PDF Converter - Setup"
echo "================================================"
echo ""

# Check Python installation
echo "Checking Python installation..."
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed."
    echo "Please install Python 3.7 or higher from https://python.org"
    exit 1
fi

PYTHON_VERSION=$(python3 --version | cut -d' ' -f2)
echo "✓ Found Python $PYTHON_VERSION"
echo ""

# Create virtual environment
echo "Creating virtual environment..."
if [ -d "venv" ]; then
    echo "⚠️  Virtual environment already exists. Skipping creation."
else
    python3 -m venv venv
    echo "✓ Virtual environment created"
fi
echo ""

# Activate virtual environment
echo "Activating virtual environment..."
source venv/bin/activate
echo "✓ Virtual environment activated"
echo ""

# Upgrade pip
echo "Upgrading pip..."
pip install --upgrade pip --quiet
echo "✓ pip upgraded"
echo ""

# Install dependencies
echo "Installing dependencies..."
echo "This may take a few minutes..."
pip install -r requirements.txt --quiet

if [ $? -eq 0 ]; then
    echo "✓ All dependencies installed successfully"
else
    echo "❌ Error installing dependencies"
    exit 1
fi
echo ""

# Make CLI executable
chmod +x cli.py
echo "✓ CLI script made executable"
echo ""

# Final message
echo "================================================"
echo "✓ Setup Complete!"
echo "================================================"
echo ""
echo "To use the converter:"
echo ""
echo "1. Activate the virtual environment:"
echo "   source venv/bin/activate"
echo ""
echo "2. Run the GUI:"
echo "   python gui.py"
echo ""
echo "   OR"
echo ""
echo "   Run the CLI:"
echo "   python cli.py your-document.docx"
echo ""
echo "For more information, see README.md"
echo ""
