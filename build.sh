#!/bin/bash
# Build script for Render deployment

set -e  # Exit on error

echo "=== Installing Python dependencies ==="
pip install --upgrade pip
pip install -r requirements.txt

echo ""
echo "=== Downloading model from Google Drive ==="
python download_model.py

echo ""
echo "=== Build completed successfully ==="
