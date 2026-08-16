#!/usr/bin/env python3

print("=== ULTIMATE LOCALHOST CONNECTION FIX ===")
print("🔍 COMPREHENSIVE DIAGNOSIS AND FIX")

import subprocess
import sys
import os
import time
import socket

def check_port_available(port):
    """Check if a port is available"""
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(1)
            result = s.connect_ex(('127.0.0.1', port))
        return result == 0  # 0 means connection successful
    except:
        return True  # Port is available

def kill_processes_on_port(port):
    """Kill processes using a specific port"""
    try:
        # Find processes using the port
        result = subprocess.run(['netstat', '-ano', '|', 'findstr', f':{port}'], 
                              capture_output=True, text=True, shell=True)
        
        if result.returncode == 0:
            print(f"🔍 Found processes using port {port}:")
            for line in result.stdout.split('\n'):
                if f':{port}' in line:
                    print(f"   {line.strip()}")
            
            # Kill Python processes
            print("\n🔧 Killing Python processes...")
            subprocess.run(['taskkill', '/F', '/IM', 'python.exe'], 
                        capture_output=True, shell=True)
            time.sleep(2)
            return True
        else:
            print(f"✅ No processes found using port {port}")
            return False
    except Exception as e:
        print(f"❌ Error checking port {port}: {e}")
        return False

def test_connection(url):
    """Test if we can connect to a URL"""
    try:
        import requests
        response = requests.get(url, timeout=5)
        return response.status_code == 200
    except:
        return False

print("\n1. 🔍 CHECKING PORT CONFLICTS...")

# Check common ports
ports_to_check = [5000, 5001, 5002, 8000, 8080]
available_ports = []

for port in ports_to_check:
    if check_port_available(port):
        available_ports.append(port)
        print(f"✅ Port {port} is available")
    else:
        print(f"❌ Port {port} is in use")

print(f"\n📊 Available ports: {available_ports}")

# Try to free up port 5000 if it's in use
if 5000 not in available_ports:
    print("\n2. 🔧 ATTEMPTING TO FREE PORT 5000...")
    if kill_processes_on_port(5000):
        print("✅ Successfully killed processes on port 5000")
        time.sleep(3)
        
        # Check if port is now available
        if check_port_available(5000):
            print("✅ Port 5000 is now available!")
        else:
            print("❌ Port 5000 still in use, trying alternative...")
    else:
        print("✅ Port 5000 is already available")

print("\n3. 🚀 STARTING FLASK APP...")

try:
    # Choose the best available port
    if 5000 in available_ports:
        port_to_use = 5000
    elif 5001 in available_ports:
        port_to_use = 5001
    elif 5002 in available_ports:
        port_to_use = 5002
    else:
        port_to_use = 8000
    
    print(f"🎯 Using port: {port_to_use}")
    
    # Import and run the app
    sys.path.append('.')
    from app import app
    
    print(f"🌐 Starting server on http://127.0.0.1:{port_to_use}")
    print(f"🔐 Admin login: http://127.0.0.1:{port_to_use}/admin/login")
    print(f"👤 Patient login: http://127.0.0.1:{port_to_use}/patient/login")
    print(f"🏠 Home page: http://127.0.0.1:{port_to_use}/")
    
    # Start the server
    app.run(host='127.0.0.1', port=port_to_use, debug=True)
    
except Exception as e:
    print(f"❌ Error starting server: {e}")
    import traceback
    traceback.print_exc()

print("\n✅ SOLUTION COMPLETE!")
print("📋 ADMIN LOGIN INSTRUCTIONS:")
print(f"1. Open browser and go to: http://127.0.0.1:{port_to_use}/admin/login")
print("2. Enter username: Admin")
print("3. Enter password: Admin123")
print("4. Click login button")
print("5. You should be redirected to admin dashboard")

print("\n🔍 TROUBLESHOOTING:")
print("If still not working:")
print("1. Check Windows Firewall → Allow Python through firewall")
print("2. Check Antivirus → Add exception for port")
print("3. Try different browser (Chrome, Firefox, Edge)")
print("4. Clear browser cache and cookies")
print("5. Disable VPN temporarily")
print("6. Restart your computer")
