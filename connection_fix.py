"""
🔧 CONNECTION TROUBLESHOOTING GUIDE
"""

import socket
import subprocess
import time

def check_server_status():
    """Check server status and provide solutions"""
    
    print("🔧 CONNECTION TROUBLESHOOTING GUIDE")
    print("=" * 50)
    print()
    
    # Check if port 5000 is in use
    print("📡 CHECKING PORT 5000 STATUS:")
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(1)
        result = sock.connect_ex(('127.0.0.1', 5000))
        sock.close()
        
        if result == 0:
            print("✅ Port 5000 is OPEN and accepting connections")
        else:
            print(f"❌ Port 5000 is CLOSED or in use (Error: {result})")
    except Exception as e:
        print(f"❌ Error checking port: {e}")
    
    print()
    
    # Check localhost resolution
    print("🌐 CHECKING LOCALHOST RESOLUTION:")
    try:
        localhost_ip = socket.gethostbyname('localhost')
        print(f"✅ localhost resolves to: {localhost_ip}")
    except Exception as e:
        print(f"❌ Error resolving localhost: {e}")
    
    print()
    
    print("🛠️ CONNECTION SOLUTIONS:")
    print()
    
    print("1. TRY DIFFERENT URLS:")
    print("   • http://127.0.0.1:5000")
    print("   • http://localhost:5000") 
    print("   • http://0.0.0.0:5000")
    print("   • http://[your-local-ip]:5000")
    print()
    
    print("2. CHECK FIREWALL SETTINGS:")
    print("   • Windows Firewall: Allow port 5000")
    print("   • Antivirus: Add exception for Python")
    print("   • Network: Check for blocked ports")
    print()
    
    print("3. SERVER STARTUP COMMANDS:")
    print("   • Option 1: python app.py")
    print("   • Option 2: python -m flask run")
    print("   • Option 3: flask run")
    print()
    
    print("4. BROWSER TROUBLESHOOTING:")
    print("   • Clear browser cache")
    print("   • Try different browser")
    print("   • Disable browser extensions")
    print("   • Check proxy settings")
    print("   • Use incognito mode")
    print()
    
    print("5. ADVANCED SERVER CONFIG:")
    print("   • Current config: host='0.0.0.0', port=5000")
    print("   • Alternative: host='127.0.0.1', port=5000")
    print("   • Alternative: host='0.0.0.0', port=5000, threaded=True")
    print()
    
    # Try to get local IP
    try:
        import socket
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        print(f"🌍 Your local IP: {local_ip}")
        print(f"🔗 Try: http://{local_ip}:5000")
        s.close()
    except:
        print("🌍 Could not determine local IP")
    
    print()
    print("🎯 QUICK FIXES TO TRY:")
    print("1. Stop any existing Python processes")
    print("2. Run: python app.py")
    print("3. Wait 10 seconds for server to start")
    print("4. Try: http://127.0.0.1:5000")
    print("5. Check Windows Firewall for Python exceptions")
    print()
    
    print("🚀 If all else fails, try this command:")
    print("python -c \"from app import app; app.run(debug=True, host='127.0.0.1', port=5000)\"")

if __name__ == "__main__":
    check_server_status()
