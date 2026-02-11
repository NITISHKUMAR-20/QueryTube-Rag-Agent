# Streamlit Cloud Deployment Checklist

Use this checklist to ensure your app is ready for deployment.

## ✅ Pre-Deployment Checklist

### Repository Setup
- [ ] Code pushed to GitHub
- [ ] `.env` file is in `.gitignore` (DO NOT commit API keys!)
- [ ] `.streamlit/secrets.toml` is in `.gitignore`
- [ ] All required files are committed:
  - [ ] `app.py`
  - [ ] `requirements.txt`
  - [ ] `.streamlit/config.toml`
  - [ ] `src/ingest.py`
  - [ ] `src/rag.py`
  - [ ] `src/vector_store.py`

### API Keys
- [ ] Have valid Groq API key from https://console.groq.com
- [ ] API key is NOT committed to GitHub
- [ ] Ready to add API key to Streamlit secrets

### Local Testing
- [ ] App runs successfully locally (`streamlit run app.py`)
- [ ] Can process YouTube videos
- [ ] Can ask questions and get responses
- [ ] No errors in console

## 🚀 Deployment Steps

### 1. Access Streamlit Cloud
- [ ] Go to https://share.streamlit.io/
- [ ] Sign in with GitHub account
- [ ] Click "New app"

### 2. Configure App
- [ ] Select your GitHub repository
- [ ] Set branch: `main` (or your default branch)
- [ ] Set main file: `app.py`
- [ ] Click "Advanced settings"

### 3. Add Secrets
- [ ] In the Secrets section, paste:
```toml
GROQ_API_KEY = "your_actual_groq_api_key_here"
GROQ_MODEL = "llama-3.3-70b-versatile"
```
- [ ] Replace with your actual API key
- [ ] Verify no extra spaces or quotes

### 4. Deploy
- [ ] Click "Deploy!"
- [ ] Wait 2-3 minutes for build
- [ ] App boots successfully

## ✅ Post-Deployment Testing

### Test Basic Functionality
- [ ] App loads without errors
- [ ] UI renders correctly
- [ ] Can enter YouTube URL
- [ ] Can click "Process Video"
- [ ] Video processes successfully
- [ ] Can ask questions
- [ ] Bot responds with answers
- [ ] Source timestamps work

### Test with Different Videos
- [ ] Try video with manual captions
- [ ] Try video with auto-generated captions
- [ ] Try long video (10+ minutes)
- [ ] Try short video (< 5 minutes)

### Performance Check
- [ ] App responds in reasonable time
- [ ] No timeout errors
- [ ] Chat interface is responsive
- [ ] No memory issues

## 🔧 Common Issues & Solutions

### "Could not retrieve transcript"
- Try videos with English captions enabled
- Some videos block transcript access
- Check video is publicly accessible

### "Module not found" errors
- Verify all packages in `requirements.txt`
- Check spelling and versions
- Try redeploying

### "API Key not found"
- Verify secrets are saved in Streamlit Cloud
- Check exact variable name: `GROQ_API_KEY`
- Restart app after updating secrets

### App won't start
- Check build logs in Streamlit Cloud
- Look for Python errors
- Verify Python version compatibility

## 📋 Maintenance

### Regular Checks
- [ ] Monitor Groq API usage
- [ ] Check for deprecation notices
- [ ] Update dependencies periodically
- [ ] Test with new model versions

### Updating App
```bash
# Make changes locally
git add .
git commit -m "Description of changes"
git push origin main

# Streamlit Cloud auto-deploys!
```

### Updating Secrets
1. Go to app dashboard
2. Click menu (⋮) → Settings
3. Update secrets
4. App restarts automatically

## 🎉 Success!

Your YouTube RAG Agent is now live on Streamlit Cloud!

Share your app URL: `https://your-app-name.streamlit.app`

---

**Need help?** Check [DEPLOYMENT.md](DEPLOYMENT.md) for detailed instructions.
