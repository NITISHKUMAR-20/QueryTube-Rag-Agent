# Deploying to Streamlit Cloud

This guide will help you deploy your YouTube RAG Agent to Streamlit Cloud.

## Prerequisites

1. A GitHub account
2. A Groq API key (get one at https://console.groq.com)
3. Your code pushed to a GitHub repository

## Step-by-Step Deployment

### 1. Prepare Your Repository

Make sure these files are in your GitHub repository:
- ✅ `app.py` - Main application
- ✅ `requirements.txt` - Python dependencies
- ✅ `.streamlit/config.toml` - Streamlit configuration
- ✅ `src/` folder with all modules
- ✅ `.gitignore` - Should include `.env` and `.streamlit/secrets.toml`

**Important:** Do NOT commit `.env` or `.streamlit/secrets.toml` with your actual API keys!

### 2. Deploy on Streamlit Cloud

1. Go to **https://share.streamlit.io/**
2. Click **"New app"**
3. Connect your GitHub account (if not already connected)
4. Select your repository: `your-username/YOUTUBE-RAG-AGENT`
5. Set the main file path: `app.py`
6. Click **"Advanced settings"**

### 3. Configure Secrets

In the **Advanced settings** section, add your secrets in the **Secrets** box:

```toml
GROQ_API_KEY = "your_actual_groq_api_key_here"
GROQ_MODEL = "llama-3.3-70b-versatile"
```

**Important:** Replace `your_actual_groq_api_key_here` with your real Groq API key from https://console.groq.com

### 4. Deploy

1. Click **"Deploy!"**
2. Wait for the app to build (usually 2-3 minutes)
3. Your app will be live at: `https://your-app-name.streamlit.app`

## Testing Your Deployment

Once deployed:
1. Open your app URL
2. Enter a YouTube video URL (try: `https://www.youtube.com/watch?v=dQw4w9WgXcQ`)
3. Click "Process Video"
4. Ask questions about the video

## Updating Your App

Streamlit Cloud automatically redeploys when you push to GitHub:

```bash
git add .
git commit -m "Update app"
git push origin main
```

## Troubleshooting

### "Could not retrieve transcript"
- Some videos don't have transcripts available
- Try videos with English captions enabled
- Check if the video is publicly accessible

### "API Key Error"
- Make sure you added `GROQ_API_KEY` in Streamlit Cloud secrets
- Verify your API key is valid at https://console.groq.com
- Check there are no extra spaces in the secrets configuration

### App Won't Start
- Check the logs in Streamlit Cloud dashboard
- Verify all dependencies are in `requirements.txt`
- Make sure `.streamlit/config.toml` is properly formatted

### Updating Secrets
1. Go to your app dashboard on Streamlit Cloud
2. Click the menu (⋮) → **Settings**
3. Go to the **Secrets** section
4. Update your secrets and click **Save**
5. The app will automatically restart

## Managing Multiple Environments

### Local Development
Use `.env` file:
```bash
# .env (not committed)
GROQ_API_KEY=your_local_key
GROQ_MODEL=llama-3.3-70b-versatile
```

### Streamlit Cloud
Use the Secrets manager in the dashboard (as shown above)

The app automatically detects which environment it's running in!

## Cost and Limits

- **Streamlit Cloud Free Tier:**
  - 1 app deployment
  - Limited resources
  - Public apps only
  
- **Groq API:**
  - Free tier available
  - Check usage limits at https://console.groq.com

## Custom Domain (Optional)

Streamlit Cloud allows custom domains on paid plans:
1. Go to app settings
2. Navigate to **Custom domain**
3. Follow the instructions to set up DNS

## Security Best Practices

- ✅ Never commit API keys to GitHub
- ✅ Use Streamlit secrets for sensitive data
- ✅ Keep `.env` in `.gitignore`
- ✅ Rotate API keys periodically
- ✅ Monitor your Groq API usage

## Need Help?

- Streamlit Community: https://discuss.streamlit.io/
- Streamlit Docs: https://docs.streamlit.io/
- This project's issues: https://github.com/your-username/YOUTUBE-RAG-AGENT/issues
