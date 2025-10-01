# DeepSeek Terminal AI for Termux 操作指南

## 项目介绍

DeepSeek Terminal AI for Termux 是一个专为Termux环境设计的AI助手，允许您在本地终端中直接使用DeepSeek大模型，并具有管理手机文件的权限，可以一键分类文件、创建文件夹、编写代码等。

## 安装方法

在Termux中输入以下命令即可自动安装：

```bash
curl -sS https://raw.githubusercontent.com/your-username/deepseek-termux/main/install.sh | bash
```

> **注意**: 此命令仅在项目发布到GitHub后才有效。请参阅 [安装指南](INSTALLATION_GUIDE.md) 了解替代安装方法。


## 启动方法

安装完成后，输入以下命令即可启动：

```bash
deepseek
```

## 首次使用

1. 首次启动时，系统会要求您输入DeepSeek API Key
2. 输入您的API Key后按回车确认
3. 系统会记住您的API Key，下次启动时无需再次输入
4. 进入AI助手界面后，您可以开始与AI交互

## 功能说明

### 基础AI对话
- 直接输入问题或请求，AI会进行回答
- 例如："你好"、"帮我写一个Python程序"

### 文件管理功能
- `cd <路径>` - 切换到指定目录
- `ls [路径]` - 列出目录内容
- `mkdir <路径>` - 创建新目录
- `create <路径>` - 创建新文件
- `read <路径>` - 读取文件内容
- `classify` - 自动分类当前目录中的文件
- `!命令` - 执行shell命令（如 `!ls -la`）

### 代码编写功能
- 切换到目标目录后，可要求AI编写代码
- 例如：先输入 `cd ~/myproject` 切换到项目目录
- 然后询问AI："帮我写一个Hello World的Python程序"

### 文件分类功能
- 在任意目录下输入 `classify` 命令
- AI会自动将文件按类型分类到不同文件夹中：
  - images/ - 图片文件
  - documents/ - 文档文件
  - code/ - 代码文件
  - videos/ - 视频文件
  - audio/ - 音频文件
  - archives/ - 压缩文件

## API Key获取

1. 访问 [DeepSeek API Dashboard](https://platform.deepseek.com/api_keys)
2. 登录您的账户
3. 创建新的API Key
4. 复制API Key并在首次启动时输入

## 注意事项

- 请妥善保管您的API Key，不要分享给他人
- API调用会产生费用，请注意控制使用量
- 所有操作都在本地进行，数据安全有保障
- AI具有文件系统访问权限，请谨慎使用

## 常见问题

Q: 安装失败怎么办？
A: 确保Termux有网络连接，然后重新运行安装命令。

Q: API Key如何更换？
A: 删除 `~/.deepseek-termux/.env` 文件，下次启动时重新输入。

Q: 如何退出程序？
A: 输入 `exit` 或 `quit` 命令，或按 Ctrl+C。

## 卸载方法

如需卸载，可执行以下命令：

```bash
rm -rf ~/.deepseek-termux
rm -f ~/bin/deepseek
rm -f ~/bin/deepseek-termux.py
```

## 开源信息

本项目完全开源，所有源代码都可在GitHub上查看，欢迎贡献和反馈。
