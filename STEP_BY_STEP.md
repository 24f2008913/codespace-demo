# GitHub Codespaces Setup - Step by Step Guide

**Email:** 24f2008913@ds.study.iitm.ac.in

---

## 📝 COMPLETE STEP-BY-STEP INSTRUCTIONS

### STEP 1: Create GitHub Repository (2 minutes)

1. Open browser and go to: **https://github.com/new**
2. Fill in:
   - Repository name: `codespace-demo`
   - Description: "CloudFirst Development Codespace Demo"
   - Visibility: **Public** ✓
   - Initialize: Check "Add a README file"
3. Click **"Create repository"**

---

### STEP 2: Upload Your Files (1 minute)

1. In your new repository, click **"Add file"** → **"Upload files"**
2. Drag and drop these 3 files:
   - `app.py`
   - `requirements.txt`  
   - `README.md`
3. Commit message: "Add FastAPI application"
4. Click **"Commit changes"**

---

### STEP 3: Create Codespace (1 minute)

1. Click the green **"Code"** button
2. Click **"Codespaces"** tab
3. Click **"Create codespace on main"**
4. Wait 30-60 seconds for initialization
5. You'll see VS Code in your browser

---

### STEP 4: Install Dependencies (30 seconds)

In the terminal at the bottom of Codespace:

```bash
pip install -r requirements.txt
```

Wait for installation to complete.

---

### STEP 5: Start Application (10 seconds)

```bash
uvicorn app:app --host 0.0.0.0 --port 8000
```

You should see:
```
INFO:     Uvicorn running on http://0.0.0.0:8000
INFO:     Application startup complete.
```

**✓ DO NOT CLOSE THIS TERMINAL!**

---

### STEP 6: Make Port Public (30 seconds)

1. Look at the **bottom panel** in VS Code
2. Click the **"PORTS"** tab (next to TERMINAL)
3. You should see a row with port **8000**
4. **Right-click** on the 8000 row
5. Hover over **"Port Visibility"**
6. Click **"Public"**
7. You'll see the lock icon change to 🌐

---

### STEP 7: Copy Your URL (10 seconds)

1. Still in the PORTS tab
2. Look at the **"Forwarded Address"** column
3. You'll see a URL like: `https://reimagined-space-xxxx-8000.app.github.dev`
4. **Click the globe icon** 🌐 next to the URL to open in browser
   OR
5. **Right-click** → **"Copy Local Address"**

---

### STEP 8: Test Your URL (10 seconds)

1. Open the copied URL in a **new browser tab**
2. You should see a styled webpage with:
   - "Hello from GitHub Codespaces!"
   - Your email: **24f2008913@ds.study.iitm.ac.in**
   - Green badges showing status

**✅ If you see this, you're done!**

---

## 🎯 YOUR FINAL URL

Your URL will look like one of these formats:
```
https://something-8000.app.github.dev
https://reimagined-space-fortnight-xxxx-8000.app.github.dev
https://stunning-eureka-xxxx-8000.app.github.dev
```

**Submit this exact URL for your assignment!**

---

## ⚠️ IMPORTANT WARNINGS

### ❌ DON'T:
- ❌ Don't stop the Codespace
- ❌ Don't close the terminal running uvicorn
- ❌ Don't press Ctrl+C in the terminal
- ❌ Don't set port to "Private"

### ✅ DO:
- ✅ Keep Codespace running
- ✅ Keep terminal open
- ✅ Keep port visibility "Public"
- ✅ Test URL before submitting

---

## 🔧 TROUBLESHOOTING

### Problem: "404 Not Found"
**Solution:**
1. Check terminal - is uvicorn still running?
2. Go to PORTS tab - is port 8000 listed?
3. Is port visibility "Public" (🌐 icon)?

### Problem: "This site can't be reached"
**Solution:**
1. Make sure you used `--host 0.0.0.0` (not 127.0.0.1)
2. Restart: Press Ctrl+C, then run uvicorn command again

### Problem: "Port already in use"
**Solution:**
```bash
pkill -f uvicorn
uvicorn app:app --host 0.0.0.0 --port 8000
```

### Problem: "Can't find PORTS tab"
**Solution:**
1. Look at the bottom panel
2. If you don't see tabs, click the **"+"** icon
3. Select **"Ports"**

---

## 📋 QUICK COPY-PASTE COMMANDS

```bash
# Install
pip install -r requirements.txt

# Run
uvicorn app:app --host 0.0.0.0 --port 8000

# Test locally
curl http://localhost:8000/health
```

---

## 🎥 VISUAL GUIDE

**Where is the PORTS tab?**
```
Bottom panel → [TERMINAL] [OUTPUT] [DEBUG CONSOLE] [PORTS] ← Here
```

**How to make port Public?**
```
PORTS tab → Right-click row 8000 → Port Visibility → Public
```

**Where to copy URL?**
```
PORTS tab → Forwarded Address column → Click 🌐 or copy text
```

---

## ✅ CHECKLIST BEFORE SUBMITTING

- [ ] Repository created on GitHub
- [ ] Files uploaded (app.py, requirements.txt)
- [ ] Codespace created and running
- [ ] Dependencies installed (`pip install`)
- [ ] Application running (`uvicorn` command)
- [ ] Terminal shows "Uvicorn running on..."
- [ ] PORTS tab shows port 8000
- [ ] Port visibility is "Public" (🌐)
- [ ] URL copied from PORTS tab
- [ ] URL tested in browser
- [ ] Email visible: 24f2008913@ds.study.iitm.ac.in
- [ ] Codespace still running

**If all checked ✓, submit your URL!**

---

**Created by:** 24f2008913@ds.study.iitm.ac.in  
**Date:** October 31, 2025
