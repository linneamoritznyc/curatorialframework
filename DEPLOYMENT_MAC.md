# DEPLOYMENT GUIDE - MacBook Air
# Curatorial Framework → GitHub

## 🚀 QUICK DEPLOYMENT (5 Minutes)

### Prerequisites Check
Open Terminal (press `Cmd + Space`, type "Terminal", press Enter)

Check if Git is installed:
```bash
git --version
```

If Git is not installed:
```bash
# Install Homebrew first (if needed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install Git
brew install git
```

---

## 📦 STEP-BY-STEP DEPLOYMENT

### Step 1: Navigate to Your Project
```bash
cd ~/Desktop/curatorialframework
```

### Step 2: Run the Deployment Script
```bash
./deploy_to_github.sh
```

### Step 3: Follow the Prompts
The script will ask you for:

1. **GitHub Repository URL**
   - Format: `https://github.com/YOUR-USERNAME/curatorialframework.git`
   - Get this from your GitHub repository page (green "Code" button)

2. **Git Username** (if not configured)
   - Your GitHub username

3. **Git Email** (if not configured)
   - Email associated with your GitHub account

4. **GitHub Password/Token**
   - For authentication, you'll need a Personal Access Token (not your password)
   - Generate one at: https://github.com/settings/tokens
   - Click "Generate new token (classic)"
   - Give it a name like "Curatorial Framework"
   - Check the "repo" scope
   - Copy the token and use it when prompted for password

---

## 🔧 ALTERNATIVE: Manual Git Commands

If you prefer manual control, use these commands:

```bash
# Navigate to project
cd ~/Desktop/curatorialframework

# Initialize Git
git init

# Configure your identity (first time only)
git config user.name "Your Name"
git config user.email "your.email@example.com"

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: Curatorial Framework"

# Add your GitHub repository as remote
git remote add origin https://github.com/YOUR-USERNAME/curatorialframework.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

---

## 🔐 GITHUB AUTHENTICATION

### Option 1: Personal Access Token (Recommended)
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Name it: "Curatorial Framework"
4. Select scopes: ✓ repo
5. Generate and copy the token
6. Use this token as your password when pushing

### Option 2: GitHub CLI (Easier)
```bash
# Install GitHub CLI
brew install gh

# Authenticate
gh auth login

# Then use the deployment script normally
```

### Option 3: SSH Keys (Most Secure)
```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your.email@example.com"

# Copy public key
cat ~/.ssh/id_ed25519.pub | pbcopy

# Add to GitHub: https://github.com/settings/keys
# Click "New SSH key" and paste

# Use SSH URL instead:
# git@github.com:YOUR-USERNAME/curatorialframework.git
```

---

## ✅ VERIFICATION

After successful deployment:

1. Visit: `https://github.com/YOUR-USERNAME/curatorialframework`
2. Verify all files are present:
   - ✓ extract_portfolio.py
   - ✓ advanced_analysis.py
   - ✓ README.md
   - ✓ QUICKSTART.md
   - ✓ requirements.txt
   - ✓ deploy_to_github.sh

3. Check the commit message appears correctly

---

## 🐛 TROUBLESHOOTING

### "Permission denied (publickey)"
**Solution**: You need to set up authentication (see above)

### "Repository not found"
**Solution**: 
- Make sure you created the repository on GitHub first
- Verify the URL is correct
- Check you have access to the repository

### "fatal: not a git repository"
**Solution**: Make sure you're in the right directory:
```bash
cd ~/Desktop/curatorialframework
pwd  # Should show: /Users/YOUR-USERNAME/Desktop/curatorialframework
```

### Script won't run: "Permission denied"
**Solution**: Make it executable:
```bash
chmod +x deploy_to_github.sh
```

### "Everything up-to-date" but files aren't on GitHub
**Solution**: 
```bash
git status  # Check what's tracked
git add .   # Add any missing files
git commit -m "Add missing files"
git push
```

---

## 📝 AFTER DEPLOYMENT

Once on GitHub, you can:

1. **Clone to other machines**:
   ```bash
   git clone https://github.com/YOUR-USERNAME/curatorialframework.git
   ```

2. **Update the repository**:
   ```bash
   git add .
   git commit -m "Update: describe your changes"
   git push
   ```

3. **Share the link** with collaborators or for portfolio purposes

---

## 🎯 NEXT STEPS

After deployment:

1. **Test the system locally**:
   ```bash
   cd ~/Desktop/curatorialframework
   pip install -r requirements.txt
   python extract_portfolio.py https://linneamoritz.com
   ```

2. **Send me the GitHub link** so I can verify the deployment

3. **Start analyzing your portfolio** and creating your curatorial framework

---

**Need help?** Just ask! I'm here to troubleshoot any deployment issues.
