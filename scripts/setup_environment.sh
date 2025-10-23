#!/bin/bash

# DDoS Lab Project Setup Script
# WARNING: For educational purposes only

echo "Setting up DDoS Lab Project environment..."
echo "⚠️  LEGAL WARNING: FOR EDUCATIONAL USE ONLY ⚠️"
echo ""

# Check Python version
python3 --version >/dev/null 2>&1
if [ $? -ne 0 ]; then
    echo "Error: Python 3 is required but not installed"
    exit 1
fi

# Create virtual environment
echo "Creating virtual environment..."
python3 -m venv ddos-lab-env

# Activate virtual environment
echo "Activating virtual environment..."
source ddos-lab-env/bin/activate

# Install requirements
echo "Installing dependencies..."
pip install -r requirements.txt

# Create necessary directories
echo "Setting up directories..."
mkdir -p logs
mkdir -p data

# Set execute permissions on scripts
chmod +x scripts/*.sh

echo ""
echo "Setup completed successfully!"
echo "To activate the environment: source ddos-lab-env/bin/activate"
echo "To run basic demo: python examples/basic_demo.py"
echo ""
echo "REMEMBER: This tool is for EDUCATIONAL PURPOSES ONLY"