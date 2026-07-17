# ToxiScan Deployment Guide

## Deploying to Render with Google Drive Model

Since the model file (`best_toxic_classifier.pth`) is over 100MB, it cannot be pushed to GitHub. Instead, we use Google Drive to host the model and download it during deployment.

### Setup Steps:

#### 1. Upload Model to Google Drive

1. Upload `best_toxic_classifier.pth` to your Google Drive
2. Right-click the file → Share → Set to "Anyone with the link can view"
3. Copy the shareable link (it will look like: `https://drive.google.com/file/d/FILE_ID_HERE/view?usp=sharing`)
4. Extract the `FILE_ID` from the link

#### 2. Configure Render

1. Go to [Render Dashboard](https://dashboard.render.com/)
2. Create a new **Web Service**
3. Connect your GitHub repository
4. Configure the service:
   - **Name**: toxiscan (or your preferred name)
   - **Environment**: Python 3
   - **Build Command**: `./build.sh`
   - **Start Command**: `gunicorn app:app`
   - **Environment Variables**: Add the following:
     - Key: `MODEL_FILE_ID`
     - Value: `YOUR_FILE_ID_FROM_GOOGLE_DRIVE`

#### 3. Deploy

Click "Create Web Service" and Render will:
1. Install dependencies from `requirements.txt`
2. Run `build.sh` which downloads the model from Google Drive
3. Start your Flask application with Gunicorn

### Local Testing

To test the download script locally:

```bash
# Set the environment variable
export MODEL_FILE_ID="your_google_drive_file_id"

# Run the download script
python download_model.py
```

### Files Created

- `.gitignore` - Excludes large model files from Git
- `download_model.py` - Downloads model from Google Drive
- `build.sh` - Render build script that runs during deployment

### Troubleshooting

If the model download fails:
1. Verify the Google Drive link is set to "Anyone with the link can view"
2. Check the `MODEL_FILE_ID` environment variable is set correctly in Render
3. Check Render build logs for error messages
4. Ensure the file ID is extracted correctly (no extra characters)

### Alternative: Direct Download URL

If you prefer, you can also use other hosting services:
- **Hugging Face Hub**: Upload to Hugging Face and use their API
- **AWS S3**: Use S3 with public read access
- **Dropbox**: Generate a direct download link
- **GitHub Releases**: Attach to a release (up to 2GB per file)
