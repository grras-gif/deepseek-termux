#!/bin/bash

# Test script to verify the installation process
# This script simulates what happens during installation

echo "🔍 Testing DeepSeek Terminal AI installation process..."

# Check if required files exist
echo "✅ Checking required files..."
if [ -f "install.sh" ]; then
    echo "   ✅ install.sh exists"
else
    echo "   ❌ install.sh missing"
    exit 1
fi

if [ -f "deepseek-termux.py" ]; then
    echo "   ✅ deepseek-termux.py exists"
else
    echo "   ❌ deepseek-termux.py missing"
    exit 1
fi

if [ -f "start.sh" ]; then
    echo "   ✅ start.sh exists"
else
    echo "   ❌ start.sh missing"
    exit 1
fi

if [ -f "README.md" ]; then
    echo "   ✅ README.md exists"
else
    echo "   ❌ README.md missing"
    exit 1
fi

if [ -f "zhidao.md" ]; then
    echo "   ✅ zhidao.md exists"
else
    echo "   ❌ zhidao.md missing"
    exit 1
fi

if [ -f "requirements.txt" ]; then
    echo "   ✅ requirements.txt exists"
else
    echo "   ❌ requirements.txt missing"
    exit 1
fi

echo "✅ All required files are present!"
echo ""
echo "📋 Installation command: curl -sS https://raw.githubusercontent.com/your-username/deepseek-termux/main/install.sh | bash"
echo "🚀 Start command: deepseek"
echo ""
echo "✅ Installation package is ready for GitHub!"
