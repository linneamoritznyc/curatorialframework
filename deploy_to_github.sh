#!/bin/bash
# GitHub Deployment Script for Curatorial Framework
# This script initializes Git and pushes to your GitHub repository

echo "=========================================="
echo "CURATORIAL FRAMEWORK - GITHUB DEPLOYMENT"
echo "=========================================="
echo ""

# Check if Git is installed
if ! command -v git &> /dev/null
then
    echo "❌ Git is not installed. Please install Git first:"
    echo "   Download from: https://git-scm.com/downloads"
    exit 1
fi

echo "✓ Git is installed"
echo ""

# Get GitHub repository URL from user
read -p "Enter your GitHub repository URL (e.g., https://github.com/yourusername/curatorialframework.git): " REPO_URL

if [ -z "$REPO_URL" ]; then
    echo "❌ No repository URL provided. Exiting."
    exit 1
fi

echo ""
echo "Repository URL: $REPO_URL"
echo ""

# Initialize Git repository if not already initialized
if [ ! -d ".git" ]; then
    echo "📦 Initializing Git repository..."
    git init
    echo "✓ Git repository initialized"
else
    echo "✓ Git repository already exists"
fi

echo ""

# Configure Git user if not set
if [ -z "$(git config user.name)" ]; then
    read -p "Enter your Git username: " GIT_NAME
    git config user.name "$GIT_NAME"
fi

if [ -z "$(git config user.email)" ]; then
    read -p "Enter your Git email: " GIT_EMAIL
    git config user.email "$GIT_EMAIL"
fi

echo "✓ Git user configured"
echo ""

# Create .gitignore if it doesn't exist
if [ ! -f ".gitignore" ]; then
    echo "📝 Creating .gitignore..."
    cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
env/
venv/
ENV/

# Generated files
portfolio_data.json
categorized_collections.json
anchor_specifications.json

# Downloaded images
moritz_portfolio/
*.jpg
*.jpeg
*.png

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Personal data
*.csv
EOF
    echo "✓ .gitignore created"
else
    echo "✓ .gitignore already exists"
fi

echo ""

# Add all files
echo "📦 Adding files to Git..."
git add .
echo "✓ Files added"
echo ""

# Create initial commit
echo "💾 Creating commit..."
git commit -m "Initial commit: Curatorial Framework portfolio analysis system

- Portfolio extraction and analysis tools
- Advanced curatorial analysis with color/geometric/subject categorization
- Automated collection framework generation
- Anchor piece specification system
- Complete documentation and quick-start guide"

echo "✓ Commit created"
echo ""

# Add remote origin
echo "🔗 Adding remote repository..."
git remote remove origin 2>/dev/null  # Remove if exists
git remote add origin "$REPO_URL"
echo "✓ Remote added: $REPO_URL"
echo ""

# Rename branch to main (if needed)
CURRENT_BRANCH=$(git branch --show-current)
if [ "$CURRENT_BRANCH" != "main" ]; then
    echo "🔄 Renaming branch to 'main'..."
    git branch -M main
    echo "✓ Branch renamed to main"
    echo ""
fi

# Push to GitHub
echo "🚀 Pushing to GitHub..."
echo ""
git push -u origin main

if [ $? -eq 0 ]; then
    echo ""
    echo "=========================================="
    echo "✅ SUCCESS!"
    echo "=========================================="
    echo ""
    echo "Your Curatorial Framework has been deployed to:"
    echo "$REPO_URL"
    echo ""
    echo "Next steps:"
    echo "1. Visit your GitHub repository in a browser"
    echo "2. Verify all files are present"
    echo "3. Run the portfolio analysis locally:"
    echo "   python extract_portfolio.py https://linneamoritz.com"
    echo ""
else
    echo ""
    echo "=========================================="
    echo "⚠️  PUSH FAILED"
    echo "=========================================="
    echo ""
    echo "Common issues and solutions:"
    echo ""
    echo "1. Authentication required:"
    echo "   - You may need to use a Personal Access Token instead of password"
    echo "   - Generate one at: https://github.com/settings/tokens"
    echo "   - Use the token as your password when prompted"
    echo ""
    echo "2. Repository doesn't exist:"
    echo "   - Create the repository on GitHub first"
    echo "   - Make sure you're using the correct URL"
    echo ""
    echo "3. Permission denied:"
    echo "   - Verify you have write access to the repository"
    echo "   - Check your GitHub authentication"
    echo ""
    echo "To try again, run: ./deploy_to_github.sh"
    echo ""
fi
