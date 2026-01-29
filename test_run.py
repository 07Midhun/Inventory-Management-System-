#!/usr/bin/env python3
import sys
import os

# Print Python path info
print("Python executable:", sys.executable)
print("Python version:", sys.version)
print("Current working directory:", os.getcwd())
print("Python path:")
for path in sys.path:
    print(f"  {path}")

try:
    import uvicorn
    print("✅ uvicorn imported successfully")
    
    # Try to import our app
    from app.main import app
    print("✅ app imported successfully")
    
    # Start the server
    print("🚀 Starting server...")
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)
    
except Exception as e:
    print(f"❌ Error: {e}")
    import traceback
    traceback.print_exc()