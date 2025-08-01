#!/bin/bash

# ============================================
# Paddle OCR PDF Translation Pipeline Installer
# ============================================

echo "Starting full setup..."
sleep 1

# Create necessary folders
echo "Creating required folders..."
mkdir -p outpdf output Translated_and_summary
sleep 1

# Update system
echo "Updating system packages..."
sudo apt update -y
sleep 1

# Install basic dependencies
echo "Installing build dependencies..."
sudo apt install -y software-properties-common
sleep 1

# Add deadsnakes PPA and install Python 3.12
if ! command -v python3.12 &> /dev/null; then
  echo "Adding Deadsnakes PPA and installing Python 3.12..."
  sudo add-apt-repository ppa:deadsnakes/ppa -y
  sudo apt update
  sudo apt install -y python3.12 python3.12-venv python3.12-dev
else
  echo "Python 3.12 already installed."
fi

# Verify Python installation
if ! command -v python3.12 &> /dev/null; then
  echo "Python 3.12 installation failed. Aborting."
  exit 1
fi
echo "Python 3.12 installed successfully."

# Optional: Create virtual environment
echo "Creating virtual environment with Python 3.12..."
python3.12 -m venv env
echo "To activate: source env/bin/activate"
