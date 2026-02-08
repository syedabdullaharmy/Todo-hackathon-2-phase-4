import sys
import os

# Add the backend directory to the sys.path so we can import 'app'
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "backend"))

from app.main import app

# Vercel needs the 'app' object to be available as a serverless function
# The app is imported from backend/app/main.py
