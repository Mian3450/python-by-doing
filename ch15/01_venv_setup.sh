#!/bin/bash
# Virtual environment setup commands
# Run these in your project directory

# Create a virtual environment
python -m venv .venv

# Activate (choose your OS)
# Windows:
#   .venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

# Install packages inside the venv
pip install requests
pip install pytest

# Save dependencies to a file
pip freeze > requirements.txt

# Later, recreate the environment:
# pip install -r requirements.txt

# Deactivate when done
deactivate

# --- Alternative: uv (faster) ---
# pip install uv
# uv venv .venv
# source .venv/bin/activate
# uv pip install requests pytest
