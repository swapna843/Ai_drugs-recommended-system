#!/usr/bin/env python3

print("=== STARTING FLASK SERVER ON PORT 5001 ===")

try:
    import sys
    import os
    sys.path.append('.')
    
    # Import your app
    from app import app
    
    print("✅ Starting Flask server...")
    print("   Host: 127.0.0.1")
    print("   Port: 5001")
    print("   Admin login: http://127.0.0.1:5001/admin/login")
    print("   Patient login: http://127.0.0.1:5001/patient/login")
    
    # Start server on port 5001
    app.run(host='127.0.0.1', port=5001, debug=True)
    
except Exception as e:
    print(f"❌ Error starting server: {e}")
    import traceback
    traceback.print_exc()
