#!/bin/bash

echo ""
echo "============================================================"
echo "  Language Flashcard Generator — Setup"
echo "============================================================"
echo ""

# Check Python 3
if command -v python3 &> /dev/null; then
    PYTHON_VERSION=$(python3 --version 2>&1)
    echo "[OK] $PYTHON_VERSION found"
else
    echo "[ERROR] Python 3 is not installed."
    echo "        Install it from: https://www.python.org/downloads/"
    exit 1
fi

# Check / Install Ollama
if command -v ollama &> /dev/null; then
    echo "[OK] Ollama is installed"
else
    echo "[..] Ollama not found. Installing..."
    echo ""

    if [[ "$OSTYPE" == "darwin"* ]]; then
        echo "     Detected macOS."
        echo "     Please install Ollama from: https://ollama.com/download/mac"
        echo "     Then re-run this script."
        exit 1
    elif [[ "$OSTYPE" == "linux-gnu"* ]]; then
        echo "     Detected Linux. Installing via official script..."
        curl -fsSL https://ollama.com/install.sh | sh
        if [ $? -ne 0 ]; then
            echo "[ERROR] Ollama installation failed."
            echo "        Install manually from: https://ollama.com/download"
            exit 1
        fi
        echo "[OK] Ollama installed"
    else
        echo "     Please install Ollama manually from: https://ollama.com/download"
        exit 1
    fi
fi

# Check if Ollama is running
if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo "[OK] Ollama is running"
else
    echo "[..] Starting Ollama..."
    ollama serve > /dev/null 2>&1 &
    sleep 2
    if curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
        echo "[OK] Ollama started"
    else
        echo "[WARN] Could not start Ollama automatically."
        echo "       Run 'ollama serve' in another terminal, then re-run this script."
        exit 1
    fi
fi

# Pull the model
echo ""
echo "[..] Checking for llama3.1 model (this may download ~2GB on first run)..."
ollama pull llama3.1

if [ $? -eq 0 ]; then
    echo "[OK] llama3.1 model ready"
else
    echo "[ERROR] Failed to pull the model."
    echo "        Try running manually: ollama pull llama3.1"
    exit 1
fi

# Done
echo ""
echo "============================================================"
echo "  Setup complete! Run the tool with:"
echo ""
echo "    python3 flashcard_generator.py"
echo ""
echo "============================================================"
echo ""
