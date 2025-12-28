#!/bin/bash
# SUPER SIMPLE DEPLOYMENT - Just double-click this file!
# For: MacBook Air users deploying to GitHub

clear
echo "╔════════════════════════════════════════════════════════════╗"
echo "║     CURATORIAL FRAMEWORK - GitHub Deployment              ║"
echo "║     Simple One-Click Setup                                ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Your GitHub repository URL
# EDIT THIS LINE with your actual repository URL:
REPO_URL="https://github.com/YOUR-USERNAME/curatorialframework.git"

echo "🎯 Target Repository: $REPO_URL"
echo ""
echo "⚠️  IMPORTANT: Before running, edit this file and replace:"
echo "   YOUR-USERNAME with your actual GitHub username"
echo ""
read -p "Press Enter to continue (or Ctrl+C to exit and edit)..."
echo ""

# Check Git installation
if ! command -v git &> /dev/null; then
    echo "❌ Git not found. Installing via Homebrew..."
    if ! command -v brew &> /dev/null; then
        echo "📦 Installing Homebrew first..."
        /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
    fi
    brew install git
fi

echo "✅ Git is ready"
echo ""

# Initialize repository
if [ ! -d ".git" ]; then
    echo "📦 Initializing Git repository..."
    git init
    git branch -M main
fi

# Configure Git (if needed)
if [ -z "$(git config user.name)" ]; then
    echo "🔧 Git user not configured. Let's set that up..."
    read -p "Enter your name (e.g., Linnea Moritz): " GIT_NAME
    git config user.name "$GIT_NAME"
fi

if [ -z "$(git config user.email)" ]; then
    read -p "Enter your email: " GIT_EMAIL
    git config user.email "$GIT_EMAIL"
fi

# Create .gitignore
cat > .gitignore << 'EOF'
# Generated data
portfolio_data.json
categorized_collections.json
anchor_specifications.json
moritz_portfolio/

# Python
__pycache__/
*.pyc
.Python
venv/

# OS
.DS_Store
EOF

# Add and commit
echo ""
echo "📦 Packaging files..."
git add .
git commit -m "Initial commit: Curatorial Framework portfolio analysis system" 2>/dev/null || echo "No changes to commit"

# Add remote and push
echo ""
echo "🚀 Deploying to GitHub..."
git remote remove origin 2>/dev/null
git remote add origin "$REPO_URL"

echo ""
echo "📤 Pushing to GitHub..."
echo "   You may be prompted for authentication..."
echo ""

git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║  ✅ SUCCESS! Your code is now on GitHub!                  ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo ""
    echo "🌐 View your repository at:"
    echo "   $REPO_URL"
    echo ""
    echo "📋 Next steps:"
    echo "   1. Visit the GitHub link above"
    echo "   2. Run: python extract_portfolio.py https://linneamoritz.com"
    echo ""
else
    echo ""
    echo "╔════════════════════════════════════════════════════════════╗"
    echo "║  ⚠️  Authentication Required                              ║"
    echo "╚════════════════════════════════════════════════════════════╝"
    echo ""
    echo "You need a GitHub Personal Access Token (not your password)"
    echo ""
    echo "Quick setup:"
    echo "1. Visit: https://github.com/settings/tokens"
    echo "2. Click 'Generate new token (classic)'"
    echo "3. Name: 'Curatorial Framework'"
    echo "4. Check: ✓ repo"
    echo "5. Generate and copy the token"
    echo "6. Run this script again and use the token when prompted"
    echo ""
    echo "Or use GitHub CLI for easier auth:"
    echo "   brew install gh"
    echo "   gh auth login"
    echo ""
fi

read -p "Press Enter to close..."
