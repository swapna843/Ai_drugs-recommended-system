import subprocess
import sys
import os

print("=== QUICK ADMIN LOGIN TEST ===")

# Test 1: Check if Flask app is running
try:
    result = subprocess.run(['curl', '-s', '-o', '/dev/null', '-w', '%{http_code}\n', 'http://127.0.0.1:5000/admin/login'], 
                           timeout=5, capture_output=True, text=True)
    
    if result.returncode == 0:
        http_code = result.stdout.strip()
        print(f"1. Server responding: HTTP {http_code}")
        
        if http_code == '200':
            print("2. ✅ Admin login page is accessible")
            print("   Try these credentials:")
            print("   Username: Admin (capital A)")
            print("   Password: Admin123 (capital A)")
        else:
            print(f"2. ❌ Server returned HTTP {http_code}")
    else:
        print("2. ❌ Server not responding - check if app is running")
        
except Exception as e:
    print(f"❌ Error: {e}")

print("\n=== SOLUTIONS ===")
print("If login fails:")
print("1. Use EXACT case: Admin (not admin)")
print("2. Use EXACT case: Admin123 (not admin123)")
print("3. Clear browser cache and cookies")
print("4. Try incognito mode")
print("5. Restart Flask app: python app.py")
print("6. Check database: drugs_recommender.db exists")
