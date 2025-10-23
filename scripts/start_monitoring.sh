#!/bin/bash

# Start Monitoring Dashboard Script

echo "Starting DDoS Lab Monitoring Dashboard..."
echo "⚠️  FOR EDUCATIONAL USE ONLY ⚠️"
echo ""

# Check if virtual environment exists
if [ ! -d "ddos-lab-env" ]; then
    echo "Virtual environment not found. Run setup_environment.sh first."
    exit 1
fi

# Activate virtual environment
source ddos-lab-env/bin/activate

# Start monitoring
python -c "
from examples.basic_demo import start_monitoring_demo
start_monitoring_demo()
"

echo "Monitoring dashboard stopped."