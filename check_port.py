import subprocess
import sys

print("=== CHECKING PORT 5000 USAGE ===")

try:
    # Check if port 5000 is in use
    result = subprocess.run(['netstat', '-ano', '|', 'findstr', ':5000'], 
                          capture_output=True, text=True, shell=True)
    
    if result.returncode == 0:
        output = result.stdout.strip()
        if output:
            print(f"✅ Port 5000 is in use:")
            print(f"   {output}")
        else:
            print("✅ Port 5000 is available")
    else:
        print("❌ Could not check port usage")
        
    # Check for Python processes
    print("\n=== CHECKING PYTHON PROCESSES ===")
    python_result = subprocess.run(['tasklist', '|', 'findstr', 'python.exe'], 
                                capture_output=True, text=True, shell=True)
    
    if python_result.returncode == 0:
        python_output = python_result.stdout.strip()
        if python_output:
            print(f"✅ Python processes found:")
            print(f"   {python_output}")
        else:
            print("✅ No Python processes found")
    else:
        print("❌ Could not check Python processes")
        
except Exception as e:
    print(f"❌ Error: {e}")

print("\n🔧 RECOMMENDATIONS:")
print("1. If port 5000 is in use, kill the process using it")
print("2. Restart Flask app with different port (5001)")
print("3. Check firewall settings")
print("4. Try accessing: http://127.0.0.1:5001/admin/login")
