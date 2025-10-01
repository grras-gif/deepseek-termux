#!/bin/bash

# DeepSeek Terminal AI for Termux - Installation Script
# This script will install all required dependencies and set up the environment

set -e  # Exit on any error

echo "🚀 Installing DeepSeek Terminal AI for Termux..."

# Check if running on Termux
if [ -z "$TERMUX_VERSION" ]; then
    echo "⚠️  This script is designed for Termux only!"
    echo "Please run this in Termux environment."
    exit 1
fi

# Update package lists
pkg update -y

# Install required packages
echo "📦 Installing required packages..."
pkg install -y python nodejs git curl wget

# Install Python packages
pip install --upgrade pip
pip install openai requests python-dotenv

# Create necessary directories
mkdir -p ~/.deepseek-termux
mkdir -p ~/deepseek-projects

# Create configuration file
touch ~/.deepseek-termux/.env

# Create main script directory
mkdir -p ~/bin
cp ./deepseek-termux.py ~/bin/deepseek-termux.py

# Make the main script executable
chmod +x ~/bin/deepseek-termux.py

# Create a convenient alias
echo '#!/bin/bash' > ~/bin/deepseek
echo 'python3 ~/bin/deepseek-termux.py "$@"' >> ~/bin/deepseek
chmod +x ~/bin/deepseek

# Add to PATH if not already there
if ! grep -q "export PATH=\$PATH:~/bin" ~/.bashrc; then
    echo 'export PATH=$PATH:~/bin' >> ~/.bashrc
fi

echo "✅ Installation completed!"
echo "To start using DeepSeek Terminal AI, run: deepseek"
