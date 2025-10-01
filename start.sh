#!/bin/bash

# DeepSeek Terminal AI for Termux - Start Script
# This script starts the DeepSeek AI terminal application

set -e  # Exit on any error

# Check if running on Termux
if [ -z "$TERMUX_VERSION" ]; then
    echo "⚠️  This script is designed for Termux only!"
    echo "Please run this in Termux environment."
    exit 1
fi

# Check if the main script exists
if [ ! -f "$HOME/bin/deepseek-termux.py" ]; then
    echo "❌ DeepSeek Terminal AI is not installed!"
    echo "Please run the installation script first:"
    echo "curl -sS https://raw.githubusercontent.com/your-username/deepseek-termux/main/install.sh | bash"
    exit 1
fi

# Start the application
python3 $HOME/bin/deepseek-termux.py "$@"
