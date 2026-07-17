#!/usr/bin/env python3
"""
Download model file from Google Drive
This script is run during deployment to fetch the large model file
"""
import os
import sys

try:
    import gdown
except ImportError:
    print("Installing gdown...")
    os.system('pip install gdown')
    import gdown

# Google Drive file ID and output filename
# To get the file ID from a Google Drive shareable link:
# https://drive.google.com/file/d/FILE_ID_HERE/view?usp=sharing
GOOGLE_DRIVE_FILE_ID = os.environ.get('MODEL_FILE_ID', '1usWS8yG4EEWfY_35FUwPjo4SgxnWfzn9')
OUTPUT_FILENAME = 'best_toxic_classifier.pth'


def download_file_from_google_drive(file_id, destination):
    """Download a file from Google Drive using gdown"""
    print(f"Downloading model from Google Drive (ID: {file_id})...")
    
    url = f'https://drive.google.com/uc?id={file_id}'
    
    try:
        gdown.download(url, destination, quiet=False)
        print(f"✓ Model downloaded successfully to {destination}")
        return True
    except Exception as e:
        print(f"ERROR: Failed to download file: {e}")
        return False


def main():
    """Main function to download the model"""
    # Check if model already exists
    if os.path.exists(OUTPUT_FILENAME):
        print(f"Model file '{OUTPUT_FILENAME}' already exists. Skipping download.")
        return 0
    
    # Validate file ID
    if GOOGLE_DRIVE_FILE_ID == 'YOUR_FILE_ID_HERE':
        print("ERROR: Please set the MODEL_FILE_ID environment variable with your Google Drive file ID")
        print("Or update the GOOGLE_DRIVE_FILE_ID in this script")
        return 1
    
    try:
        download_file_from_google_drive(GOOGLE_DRIVE_FILE_ID, OUTPUT_FILENAME)
        
        # Verify the file exists and has content
        if os.path.exists(OUTPUT_FILENAME):
            file_size = os.path.getsize(OUTPUT_FILENAME)
            print(f"✓ Verification: File size is {file_size / (1024*1024):.2f} MB")
            return 0
        else:
            print("ERROR: File download failed")
            return 1
            
    except Exception as e:
        print(f"ERROR downloading model: {e}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
