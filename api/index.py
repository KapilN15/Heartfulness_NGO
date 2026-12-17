"""
Vercel serverless entrypoint.
Vercel's Python runtime looks for a WSGI-callable named `app`
inside a file under the /api directory.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from app import create_app

app = create_app()
