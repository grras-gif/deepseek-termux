# DeepSeek Terminal AI for Termux - Quick Reference

## Installation (安装)
```bash
curl -sS https://raw.githubusercontent.com/your-username/deepseek-termux/main/install.sh | bash
```

> **Note**: This command will work after the project is published to GitHub. See [Installation Guide](INSTALLATION_GUIDE.md) for alternative installation methods.


## Start (启动)
```bash
deepseek
```

## First Time Setup (首次设置)
1. Run `deepseek` command
2. Enter your DeepSeek API Key when prompted
3. API Key will be saved for future use

## Available Commands (可用命令)

| Command | Description | Example |
|---------|-------------|---------|
| `cd <path>` | Change directory | `cd ~/Documents` |
| `ls [path]` | List directory contents | `ls` or `ls ~/Downloads` |
| `mkdir <path>` | Create directory | `mkdir ~/new_folder` |
| `create <path>` | Create file | `create ~/test.txt` |
| `read <path>` | Read file content | `read ~/config.json` |
| `classify` | Organize files by type | `classify` |
| `!command` | Execute shell command | `!ls -la` |
| `exit/quit` | Exit AI assistant | `exit` |

## File Organization (文件分类)
The `classify` command organizes files into:
- `images/` - Image files (.jpg, .png, etc.)
- `documents/` - Document files (.pdf, .txt, etc.)
- `code/` - Code files (.py, .js, etc.)
- `videos/` - Video files (.mp4, .avi, etc.)
- `audio/` - Audio files (.mp3, .wav, etc.)
- `archives/` - Archive files (.zip, .rar, etc.)

## Code Generation (代码生成)
1. Navigate to your project directory: `cd ~/myproject`
2. Ask AI to create code: "Write a Python program that..."

## Security (安全)
- API Key stored in `~/.deepseek-termux/.env`
- Runs entirely on your device
- No external data transmission except API calls
