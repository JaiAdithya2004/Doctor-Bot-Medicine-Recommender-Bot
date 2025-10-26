# Git & GitHub Setup Guide

## 📋 Prerequisites
- Git installed on your system
- A GitHub account
- Your project ready to push

## 🚀 Step-by-Step Commands

### Step 1: Initialize Git Repository (If not already initialized)
```bash
git init
```

### Step 2: Create .gitignore File
Create a `.gitignore` file to exclude sensitive files:

```gitignore
# Virtual Environment
venv/
env/
ENV/
.venv

# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
*.egg-info/
dist/
build/

# Environment Variables
.env
.env.local

# IDE
.vscode/
.idea/
*.swp
*.swo
*~

# FAISS Index (optional - comment out if you want to push)
faiss_index/

# OS
.DS_Store
Thumbs.db

# Jupyter Notebook checkpoints
.ipynb_checkpoints/

# Logs
*.log

# Model files (if any)
*.bin
*.safetensors

# Data folder (optional - comment out if you want to push PDFs)
# data/
```

### Step 3: Add Files to Git
```bash
# Add all files
git add .

# Or add specific files
git add *.py
git add requirements.txt
git add README.md
git add templates/
git add src/
```

### Step 4: Commit Changes
```bash
git commit -m "Initial commit: Doctor Chatbot project setup"
```

### Step 5: Create GitHub Repository
1. Go to https://github.com
2. Click the "+" icon → "New repository"
3. Name it: `DoctorChatbot`
4. **DON'T** initialize with README, .gitignore, or license
5. Click "Create repository"

### Step 6: Add Remote Repository
```bash
# Replace 'your-username' with your GitHub username
git remote add origin https://github.com/your-username/DoctorChatbot.git

# Or if using SSH
git remote add origin git@github.com:your-username/DoctorChatbot.git
```

### Step 7: Push to GitHub
```bash
# Push to main branch
git branch -M main
git push -u origin main

# If you get authentication error, use personal access token instead of password
# Get token from: GitHub → Settings → Developer settings → Personal access tokens
```

## 🔐 GitHub Authentication

### Option 1: Personal Access Token (Recommended)
1. Go to: https://github.com/settings/tokens
2. Click "Generate new token (classic)"
3. Select scopes: `repo`, `workflow`
4. Copy the token
5. Use token as password when pushing

### Option 2: SSH Key
```bash
# Generate SSH key
ssh-keygen -t ed25519 -C "your_email@example.com"

# Add to ssh-agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Copy public key
cat ~/.ssh/id_ed25519.pub

# Add to GitHub: Settings → SSH and GPG keys → New SSH key
```

## 📝 Complete Command Sequence

```bash
# 1. Initialize git
git init

# 2. Add files
git add .

# 3. Commit
git commit -m "Initial commit: Doctor Chatbot with AI-powered medical assistant"

# 4. Add remote (replace username)
git remote add origin https://github.com/your-username/DoctorChatbot.git

# 5. Create main branch and push
git branch -M main
git push -u origin main
```

## 🔄 Future Updates

After making changes:

```bash
# Check status
git status

# Add changes
git add .

# Commit changes
git commit -m "Description of changes"

# Push to GitHub
git push
```

## 📋 What to Push and What NOT to Push

### ✅ Push These:
- Source code (`.py` files)
- Templates and static files
- Requirements file
- README and documentation
- Configuration files (without sensitive data)

### ❌ DON'T Push These:
- `.env` file (contains API keys)
- `venv/` or `env/` folders
- `__pycache__/` folders
- `faiss_index/` (can be large, regenerate locally)
- Large PDF files in `data/`

## 🛠️ Troubleshooting

### Error: "remote origin already exists"
```bash
# Remove existing remote
git remote remove origin

# Add new remote
git remote add origin https://github.com/your-username/DoctorChatbot.git
```

### Error: "refusing to merge unrelated histories"
```bash
git pull origin main --allow-unrelated-histories
```

### Error: Authentication failed
```bash
# Update credentials
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Use personal access token instead of password
```

### Undo last commit (if you made a mistake)
```bash
git reset --soft HEAD~1  # Keep changes
git reset --hard HEAD~1  # Remove changes
```

## 📚 Useful Git Commands

```bash
# Check status
git status

# View commit history
git log

# View remote URL
git remote -v

# Pull latest changes
git pull

# Create a new branch
git checkout -b feature/new-feature

# Switch branches
git checkout main

# Merge branches
git merge feature/new-feature
```
