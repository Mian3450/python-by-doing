# API keys from environment
import os

# Option 1: os.environ
api_key = os.environ.get("API_KEY")
if api_key:
    print(f"Key found: {api_key[:4]}...")
else:
    print("No API_KEY set")
    print("Set it with:")
    print("  export API_KEY=your_key")

# Option 2: python-dotenv
# First: pip install python-dotenv
# Create .env file with: API_KEY=xxx
# Add .env to .gitignore!
try:
    from dotenv import load_dotenv
    load_dotenv()
    key = os.environ.get("API_KEY")
    if key:
        print(f"From .env: {key[:4]}...")
except ImportError:
    print(
        "python-dotenv not installed"
    )
