#!/usr/bin/env python3
"""
FastAPI startup script for development.
Run this from the backend directory: python run.py
"""

import os
import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

if __name__ == "__main__":
    os.chdir(Path(__file__).parent)
    
    # Initialize database
    from app.db.init_db import init_db
    init_db()
    
    # Run the server
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
