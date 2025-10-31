# CloudFirst Development - GitHub Codespaces Demo

**Email:** 24f2008913@ds.study.iitm.ac.in

## 🚀 Quick Start in GitHub Codespaces

### Step 1: Create a GitHub Repository

1. Go to https://github.com/new
2. Repository name: `codespace-demo`
3. Make it Public
4. Click "Create repository"

### Step 2: Upload Files

Upload these files to your repository:
- `app.py`
- `requirements.txt`
- `README.md`

### Step 3: Create Codespace

1. Go to your repository: `https://github.com/YOUR-USERNAME/codespace-demo`
2. Click the green "Code" button
3. Click "Codespaces" tab
4. Click "Create codespace on main"
5. Wait for Codespace to initialize (30-60 seconds)

### Step 4: Install Dependencies

In the Codespace terminal, run:
```bash
pip install -r requirements.txt
```

### Step 5: Start the Application

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
```

### Step 6: Configure Port Forwarding

1. Look at the bottom panel in VS Code
2. Click the "PORTS" tab
3. You should see port 8000 listed
4. Right-click on port 8000
5. Select "Port Visibility" → "Public"
6. Copy the "Forwarded Address" (looks like: `https://xxxx-8000.app.github.dev`)

### Step 7: Test Your URL

1. Open the copied URL in a new browser tab
2. You should see the styled webpage with your email: 24f2008913@ds.study.iitm.ac.in
3. Submit this URL for your assignment

## 📋 Alternative: Using GitHub CLI

If you have GitHub CLI installed:

```bash
# Create codespace
gh codespace create --repo YOUR-USERNAME/codespace-demo

# List codespaces
gh codespace list

# Connect to codespace
gh codespace ssh
```

## 🌐 Endpoints

- `/` - Main page (HTML with your email)
- `/api/info` - JSON endpoint with information
- `/health` - Health check endpoint

## ⚠️ Important Notes

1. **Keep Codespace Running**: Don't stop the Codespace until after submitting the quiz
2. **Port Must Be Public**: Make sure port visibility is set to "Public" not "Private"
3. **Application Must Be Running**: The uvicorn command must be active in the terminal
4. **Use HTTPS URL**: The forwarded URL uses HTTPS, not HTTP

## 🔍 Troubleshooting

**Problem: 404 Error**
- Check if uvicorn is still running in the terminal
- Verify port 8000 is listed in the PORTS tab
- Ensure port visibility is "Public"

**Problem: Connection Refused**
- Make sure you're using `--host 0.0.0.0` (not 127.0.0.1)
- Restart the application

**Problem: URL Not Working**
- Copy the URL from the PORTS tab, not the browser address bar
- Wait a few seconds after setting port to Public
- Try refreshing the Codespace ports panel

## 📱 Quick Commands Reference

```bash
# Install dependencies
pip install -r requirements.txt

# Run application
uvicorn app:app --host 0.0.0.0 --port 8000

# Run in background (alternative)
nohup uvicorn app:app --host 0.0.0.0 --port 8000 &

# Check if running
curl http://localhost:8000/health

# Stop background process
pkill -f uvicorn
```

## 🎯 What to Submit

Your forwarded URL should look like:
```
https://reimagined-space-fortnight-xxxx-8000.app.github.dev
```

Or similar pattern from GitHub Codespaces.

---

**Created by:** 24f2008913@ds.study.iitm.ac.in  
**Course:** CloudFirst Development Case Study
