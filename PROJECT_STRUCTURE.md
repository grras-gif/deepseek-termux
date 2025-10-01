# DeepSeek Terminal AI for Termux - Project Structure

## Overview
This document describes the structure of the DeepSeek Terminal AI for Termux project.

## File Structure
```
deepseek-termux/
├── install.sh              # Installation script for Termux
├── start.sh               # Start script to launch the application
├── deepseek-termux.py     # Main Python application
├── requirements.txt       # Python dependencies
├── .env.example           # Example environment configuration
├── README.md              # Main project documentation
├── zhidao.md              # Chinese user guide (操作指南)
├── USAGE.md               # Quick reference guide
├── demo.sh                # Demo script showing usage
├── test_install.sh        # Test script for installation verification
├── .github/
│   └── workflows/
│       └── test.yml       # GitHub Actions workflow
```

## File Descriptions

### Core Files
- `install.sh`: The installation script that users run to install the application
- `start.sh`: The script that starts the application after installation
- `deepseek-termux.py`: The main Python application with all functionality
- `requirements.txt`: Lists all required Python packages

### Documentation Files
- `README.md`: Main project documentation in English
- `zhidao.md`: Chinese user guide with detailed instructions
- `USAGE.md`: Quick reference guide for common commands
- `PROJECT_STRUCTURE.md`: This file

### Utility Files
- `.env.example`: Example configuration file for API keys
- `demo.sh`: Shows how to use the application
- `test_install.sh`: Verifies the installation package is complete

### CI/CD
- `.github/workflows/test.yml`: GitHub Actions workflow for testing

## Key Features in Code
The main application (`deepseek-termux.py`) includes:

1. **API Integration**: Connects to DeepSeek API with secure key storage
2. **File Management**: Read, write, create, and organize files
3. **Directory Navigation**: Change directories, list contents
4. **File Classification**: Automatically organize files by type
5. **Secure Storage**: Safely store API keys in user's home directory
6. **Terminal Interface**: Interactive command-line interface with special commands

## Installation Process
1. User runs the install script
2. Script installs required dependencies (Python, Node.js, etc.)
3. Script copies main application to user's bin directory
4. Creates convenient aliases
5. Sets up PATH variables

## Usage Flow
1. User starts application with `deepseek` command
2. If first run, user enters API key (saved for future use)
3. Interactive terminal interface starts
4. User can chat with AI or use special commands
5. AI has access to file system for management tasks
