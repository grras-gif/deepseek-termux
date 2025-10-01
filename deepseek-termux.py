#!/usr/bin/env python3
"""
DeepSeek Terminal AI for Termux
A tool that allows running DeepSeek AI model locally in Termux
with file management capabilities.
"""

import os
import sys
import json
import readline  # For better command line experience
from pathlib import Path
import getpass
import subprocess
from openai import OpenAI
from dotenv import load_dotenv


class DeepSeekTerminalAI:
    def __init__(self):
        self.api_key = None
        self.client = None
        self.current_directory = os.getcwd()
        self.config_dir = Path.home() / '.deepseek-termux'
        self.config_file = self.config_dir / '.env'
        
        # Load existing configuration
        self.load_config()
        
    def load_config(self):
        """Load configuration from .env file"""
        if self.config_file.exists():
            load_dotenv(self.config_file)
            self.api_key = os.getenv('DEEPSEEK_API_KEY')
            
    def save_config(self):
        """Save configuration to .env file"""
        self.config_dir.mkdir(exist_ok=True)
        with open(self.config_file, 'w') as f:
            f.write(f'DEEPSEEK_API_KEY={self.api_key}\n')
            
    def get_api_key(self):
        """Get API key from user or config"""
        if not self.api_key:
            print("🔑 Please enter your DeepSeek API key:")
            self.api_key = getpass.getpass("API Key: ")
            self.save_config()
            print("✅ API key saved successfully!")
        return self.api_key
        
    def initialize_client(self):
        """Initialize the OpenAI client with DeepSeek API"""
        api_key = self.get_api_key()
        # DeepSeek API uses OpenAI-compatible endpoint
        self.client = OpenAI(
            api_key=api_key,
            base_url="https://api.deepseek.com"
        )
        
    def chat_with_ai(self, message, system_prompt="You are an AI assistant that helps with file management and coding tasks in Termux."):
        """Send message to DeepSeek API and return response"""
        if not self.client:
            self.initialize_client()
            
        try:
            response = self.client.chat.completions.create(
                model="deepseek-chat",
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": message}
                ],
                stream=True
            )
            
            full_response = ""
            for chunk in response:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    print(content, end='', flush=True)
                    full_response += content
            print()  # New line after response
            
            return full_response
        except Exception as e:
            print(f"❌ Error communicating with DeepSeek API: {e}")
            return None
            
    def execute_command(self, command):
        """Execute a system command safely"""
        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True, cwd=self.current_directory)
            if result.returncode == 0:
                print(result.stdout)
                return result.stdout
            else:
                print(f"❌ Command failed: {result.stderr}")
                return None
        except Exception as e:
            print(f"❌ Error executing command: {e}")
            return None
            
    def list_directory(self, path='.'):
        """List directory contents"""
        try:
            abs_path = os.path.abspath(os.path.join(self.current_directory, path))
            if os.path.isdir(abs_path):
                items = os.listdir(abs_path)
                print(f"📁 Contents of {abs_path}:")
                for item in items:
                    item_path = os.path.join(abs_path, item)
                    if os.path.isdir(item_path):
                        print(f"  📁 {item}/")
                    else:
                        print(f"  📄 {item}")
            else:
                print(f"❌ Directory does not exist: {abs_path}")
        except Exception as e:
            print(f"❌ Error listing directory: {e}")
            
    def create_directory(self, path):
        """Create a directory"""
        try:
            abs_path = os.path.abspath(os.path.join(self.current_directory, path))
            os.makedirs(abs_path, exist_ok=True)
            print(f"✅ Directory created: {abs_path}")
        except Exception as e:
            print(f"❌ Error creating directory: {e}")
            
    def create_file(self, path, content=""):
        """Create a file with optional content"""
        try:
            abs_path = os.path.abspath(os.path.join(self.current_directory, path))
            with open(abs_path, 'w') as f:
                f.write(content)
            print(f"✅ File created: {abs_path}")
        except Exception as e:
            print(f"❌ Error creating file: {e}")
            
    def read_file(self, path):
        """Read a file's content"""
        try:
            abs_path = os.path.abspath(os.path.join(self.current_directory, path))
            with open(abs_path, 'r') as f:
                content = f.read()
            print(f"📄 Content of {abs_path}:")
            print(content)
            return content
        except Exception as e:
            print(f"❌ Error reading file: {e}")
            return None
            
    def change_directory(self, path):
        """Change current working directory"""
        try:
            abs_path = os.path.abspath(os.path.join(self.current_directory, path))
            if os.path.isdir(abs_path):
                self.current_directory = abs_path
                print(f"✅ Changed directory to: {abs_path}")
                return True
            else:
                print(f"❌ Directory does not exist: {abs_path}")
                return False
        except Exception as e:
            print(f"❌ Error changing directory: {e}")
            return False
            
    def classify_files(self, directory='.'):
        """Classify files in a directory and organize them into folders"""
        try:
            abs_dir = os.path.abspath(os.path.join(self.current_directory, directory))
            if not os.path.isdir(abs_dir):
                print(f"❌ Directory does not exist: {abs_dir}")
                return
                
            # Define file type categories
            extensions = {
                'images': ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.webp'],
                'documents': ['.txt', '.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx'],
                'code': ['.py', '.js', '.ts', '.java', '.cpp', '.c', '.h', '.html', '.css', '.json', '.xml'],
                'videos': ['.mp4', '.avi', '.mkv', '.mov', '.wmv'],
                'audio': ['.mp3', '.wav', '.flac', '.aac', '.ogg'],
                'archives': ['.zip', '.rar', '.tar', '.gz', '.7z']
            }
            
            # Create category directories
            for category in extensions.keys():
                cat_dir = os.path.join(abs_dir, category)
                os.makedirs(cat_dir, exist_ok=True)
                
            # Move files to appropriate directories
            for filename in os.listdir(abs_dir):
                filepath = os.path.join(abs_dir, filename)
                if os.path.isfile(filepath):
                    moved = False
                    for category, ext_list in extensions.items():
                        if any(filename.lower().endswith(ext) for ext in ext_list):
                            dest = os.path.join(abs_dir, category, filename)
                            os.rename(filepath, dest)
                            print(f"✅ Moved {filename} to {category}/")
                            moved = True
                            break
                    if not moved:
                        # Files that don't match any category stay in the original directory
                        pass
                        
            print("✅ File classification completed!")
        except Exception as e:
            print(f"❌ Error during file classification: {e}")
            
    def run(self):
        """Main loop for the AI terminal"""
        print("🤖 Welcome to DeepSeek Terminal AI for Termux!")
        print("💡 You can:")
        print("   - Type your request normally to chat with AI")
        print("   - Use 'cd <path>' to change directory")
        print("   - Use 'ls [path]' to list directory contents")
        print("   - Use 'mkdir <path>' to create a directory")
        print("   - Use 'create <path>' to create a file")
        print("   - Use 'read <path>' to read a file")
        print("   - Use 'classify' to organize files in current directory")
        print("   - Use 'exit' or 'quit' to exit")
        print()
        
        # Get API key if not already set
        self.get_api_key()
        
        while True:
            try:
                # Show current directory in prompt
                prompt_dir = self.current_directory.replace(str(Path.home()), '~')
                user_input = input(f"📁 {prompt_dir}$ ").strip()
                
                if not user_input:
                    continue
                    
                # Handle special commands
                if user_input.lower() in ['exit', 'quit']:
                    print("👋 Goodbye!")
                    break
                elif user_input.lower().startswith('cd '):
                    path = user_input[3:].strip()
                    self.change_directory(path)
                elif user_input.lower().startswith('ls'):
                    parts = user_input.split(' ', 1)
                    path = parts[1] if len(parts) > 1 else '.'
                    self.list_directory(path)
                elif user_input.lower().startswith('mkdir '):
                    path = user_input[6:].strip()
                    self.create_directory(path)
                elif user_input.lower().startswith('create '):
                    path = user_input[7:].strip()
                    print("Enter file content (press Ctrl+D when finished):")
                    content = sys.stdin.read()
                    self.create_file(path, content)
                elif user_input.lower().startswith('read '):
                    path = user_input[5:].strip()
                    self.read_file(path)
                elif user_input.lower() == 'classify':
                    self.classify_files()
                elif user_input.lower().startswith('!'):
                    # Execute shell command
                    command = user_input[1:]
                    self.execute_command(command)
                else:
                    # Send to AI
                    self.chat_with_ai(user_input)
                    
            except KeyboardInterrupt:
                print("\n👋 Goodbye!")
                break
            except EOFError:
                print("\n👋 Goodbye!")
                break


def main():
    ai = DeepSeekTerminalAI()
    ai.run()


if __name__ == "__main__":
    main()
