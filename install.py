#!/usr/bin/env python3
"""
Installation script for Voice Chat Assistant
"""

import subprocess
import sys
import os
import platform

def run_command(command, description):
    print(f"Running: {description}")
    try:
        result = subprocess.run(command, shell=True, check=True, capture_output=True, text=True)
        print(f"✓ {description} completed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ {description} failed: {e}")
        print(f"Error output: {e.stderr}")
        return False

def check_python_version():
    if sys.version_info < (3, 8):
        print("✗ Python 3.8 or higher is required")
        return False
    print(f"✓ Python {sys.version_info.major}.{sys.version_info.minor} detected")
    return True

def install_dependencies():
    print("Installing Python dependencies...")
    return run_command(f"{sys.executable} -m pip install -r requirements.txt", "Installing Python packages")

def check_ollama():
    try:
        result = subprocess.run(["ollama", "--version"], capture_output=True, text=True)
        print(f"✓ Ollama detected: {result.stdout.strip()}")
        return True
    except FileNotFoundError:
        print("✗ Ollama not found. Please install Ollama from https://ollama.ai/")
        return False

def create_jarvis_model():
    print("Creating Jarvis model...")
    return run_command("ollama create jarvis -f Modelfile", "Creating Ollama model")

def main():
    print("Voice Chat Assistant - Installation Script")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Install Python dependencies
    if not install_dependencies():
        print("Failed to install Python dependencies")
        sys.exit(1)
    
    # Check if Ollama is installed
    if not check_ollama():
        print("\nPlease install Ollama from https://ollama.ai/ and run this script again")
        sys.exit(1)
    
    # Create Jarvis model
    if not create_jarvis_model():
        print("Failed to create Jarvis model")
        sys.exit(1)
    
    print("\n" + "=" * 50)
    print("Installation completed successfully!")
    print("\nTo start the application:")
    print("1. Start Ollama: ollama serve")
    print("2. Run the app: python main.py")
    print("\nFor more information, see the README.md file")

if __name__ == "__main__":
    main()
