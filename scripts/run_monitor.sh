#!/bin/bash

# Navigate to the project directory
cd "$(dirname "$0")/.."

# Activate Python virtual environment
source venv/bin/activate

# Run the system monitoring program
python src/monitor.py
