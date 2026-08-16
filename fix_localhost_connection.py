#!/usr/bin/env python3

print("=== LOCALHOST CONNECTION FIX ===")

print("🔍 COMMON CAUSES OF ERR_CONNECTION_REFUSED:")
print("1. Port 5000 already in use by another application")
print("2. Firewall blocking the connection")
print("3. Proxy settings interfering")
print("4. Server not running properly")
print("5. Network configuration issues")
print("6. Browser cache issues")

print("\n🔧 SOLUTIONS TO TRY:")

print("SOLUTION 1: Check Port Usage")
print("• Open Command Prompt as Administrator")
print("• Run: netstat -ano | findstr :5000")
print("• If port 5000 is in use, kill that process")
print("• Run: taskkill /F /IM python.exe (to kill any Python processes)")

print("\nSOLUTION 2: Check Firewall")
print("• Windows Firewall: Allow Python through firewall")
print("• Antivirus: Temporarily disable or add exception")
print("• Corporate firewall: Contact IT department")

print("\nSOLUTION 3: Check Server Status")
print("• Make sure Flask app is running")
print("• Check for error messages in terminal")
print("• Verify app.py is not crashing")

print("\nSOLUTION 4: Try Different Port")
print("• Modify app.py to use port 5001:")
print("  app.run(host='127.0.0.1', port=5001, debug=True)")
print("• Then access: http://127.0.0.1:5001/admin/login")

print("\nSOLUTION 5: Check Network Settings")
print("• Disable VPN temporarily")
print("• Clear browser cache and cookies")
print("• Try different browser (Chrome, Firefox, Edge)")
print("• Check hosts file (C:\\Windows\\System32\\drivers\\etc\\hosts)")

print("\nSOLUTION 6: Restart Everything")
print("• Save all work")
print("• Restart computer")
print("• Start fresh: python app.py")
print("• Try admin login again")

print("\n🔍 QUICK DIAGNOSTIC COMMANDS:")
print("1. Check if port is in use:")
print("   netstat -ano | findstr :5000")

print("2. Kill all Python processes:")
print("   taskkill /F /IM python.exe")

print("3. Check if Flask is running:")
print("   curl -s http://127.0.0.1:5000")

print("4. Try different port:")
print("   python -c \"from app import app; app.run(port=5001)\"")

print("\n✅ After trying these solutions, the admin login should work!")
print("   Username: Admin")
print("   Password: Admin123")
print("   URL: http://127.0.0.1:5000/admin/login")
