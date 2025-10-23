#!/bin/bash

# Cleanup Script for DDoS Lab Project

echo "Cleaning up DDoS Lab Project environment..."
echo ""

# Deactivate virtual environment if active
deactivate 2>/dev/null

# Remove virtual environment
if [ -d "ddos-lab-env" ]; then
    echo "Removing virtual environment..."
    rm -rf ddos-lab-env
fi

# Remove logs and cache
echo "Cleaning up logs and cache..."
rm -rf logs/*
rm -rf __pycache__
rm -rf src/__pycache__
rm -rf src/*/__pycache__

# Remove Python cache files
find . -name "*.pyc" -delete
find . -name "__pycache__" -type d -exec rm -rf {} + 2>/dev/null

echo "Cleanup completed!"