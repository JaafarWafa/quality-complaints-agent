#!/usr/bin/env bash
# Runs once, when the codespace is created.
set -e
pip install -r requirements.txt
if ! command -v zstd >/dev/null; then
  sudo apt-get update || true
  sudo apt-get install -y zstd
fi
curl -fsSL https://ollama.com/install.sh | sh
bash .devcontainer/start.sh
ollama pull llama3.2
