# DeepSeek Terminal AI for Termux

A powerful AI assistant that runs directly in your Termux terminal, allowing you to interact with the DeepSeek language model with full file system access.

## Features

- 🤖 **AI Assistant**: Access DeepSeek's powerful language model directly from your terminal
- 📁 **File Management**: AI can read, write, and organize files on your device
- 📂 **Directory Navigation**: Change directories, list contents, create folders
- 🧹 **File Classification**: Automatically organize files into categorized folders
- 💻 **Code Generation**: AI can write code in any directory you specify
- 🔐 **Secure API Key Storage**: Your API key is stored securely and remembered for future sessions
- 📱 **Termux Optimized**: Specifically designed for the Termux environment

## Installation

To install DeepSeek Terminal AI, run this single command in your Termux terminal:

```bash
curl -sS https://raw.githubusercontent.com/your-username/deepseek-termux/main/install.sh | bash
```

> **Note**: This command will work after the project is published to GitHub. See [Installation Guide](INSTALLATION_GUIDE.md) for alternative installation methods.


## Usage

After installation, you can start the AI assistant with:

```bash
deepseek
```

## Commands

Once the AI assistant is running, you can use these special commands:

- `cd <path>` - Change to a different directory
- `ls [path]` - List directory contents
- `mkdir <path>` - Create a new directory
- `create <path>` - Create a new file
- `read <path>` - Read a file's content
- `classify` - Organize files in current directory into categorized folders
- `!command` - Execute a shell command (e.g., `!ls -la`)
- `exit` or `quit` - Exit the AI assistant

## Getting Started

1. Get your DeepSeek API key from [DeepSeek API Dashboard](https://platform.deepseek.com/api_keys)
2. Run the installation command above
3. Start the assistant with `deepseek`
4. Enter your API key when prompted (it will be saved for future use)
5. Start chatting with the AI and managing your files!

## Examples

- "Create a Python script that prints 'Hello World'"
- "Organize my files into categories"
- "Read the file config.json"
- "Write a JavaScript function to calculate factorial"

## Security

- Your API key is stored locally in `~/.deepseek-termux/.env`
- The application runs entirely on your device
- No data is sent to external servers except API requests to DeepSeek

## License

This project is open source and available under the MIT License.
