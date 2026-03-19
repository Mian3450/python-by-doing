#!/bin/bash
# Git essentials for Python projects

# --- One-time setup ---
git config --global user.name "Your Name"
git config --global user.email "you@email.com"

# --- Starting a new repository ---
cd my-project
git init

# --- The basic workflow ---

# Check what's changed
git status

# Stage specific files for commit
git add src/my_package/main.py
git add tests/test_main.py

# Commit with a descriptive message
git commit -m "Add greet function and tests"

# View commit history
git log --oneline

# See what changed in a file
git diff src/my_package/main.py

# --- Create .gitignore BEFORE first commit ---
# See the chapter for a complete template

# --- Push to GitHub ---
# 1. Create a repo on github.com first
# 2. Then connect and push:
git remote add origin \
    https://github.com/you/my-project.git
git branch -M main
git push -u origin main

# After that, just:
# git add .
# git commit -m "Your message"
# git push
