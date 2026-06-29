#!/bin/bash

echo "=========================================="
echo " Installing iPad Mini AI Workstation"
echo "=========================================="

# Create local scripts directory if it doesn't exist
mkdir -p ~/scripts

# Copy configuration files to the user's home directory
echo "Copying bash profiles to ~/.bashrc and ~/.bash_profile..."
cp scripts/bashrc_ipad ~/.bashrc
cp scripts/bash_profile_ipad ~/.bash_profile

# Copy Python scripts and shell utilities
echo "Copying local chat client and utilities to ~/scripts/..."
cp scripts/local_chat.py ~/scripts/
cp scripts/chat.sh ~/scripts/
cp scripts/setup_ecdsa.sh ~/scripts/

# Ensure scripts are executable
chmod +x ~/scripts/local_chat.py
chmod +x ~/scripts/chat.sh
chmod +x ~/scripts/setup_ecdsa.sh

echo "=========================================="
echo " Installation Complete!"
echo " Please run: source ~/.bashrc"
echo " or restart your terminal app to apply."
echo "=========================================="
echo " Don't forget to copy .env.template to ~/.env and insert your OCI IP and API keys."
