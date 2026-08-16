import requests
import json

# Test AI drug recommendations directly
base_url = "http://127.0.0.1:5000"

print("🔍 TESTING AI DRUG RECOMMENDATIONS")
print("=" * 50)

# Test the clinical dataset directly first
try:
    response = requests.get(f"{base_url}/api/drugs/diabetes", timeout=5)
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Diabetes Drugs API: {data.get('count', 0)} drugs")
        if data.get('drugs'):
            print(f"   Sample drugs: {data['drugs'][:5]}")
    else:
        print(f"❌ Diabetes Drugs API: {response.status_code}")
except Exception as e:
    print(f"❌ Error testing diabetes drugs: {e}")

# Test migraine drugs
try:
    response = requests.get(f"{base_url}/api/drugs/migraine", timeout=5)
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Migraine Drugs API: {data.get('count', 0)} drugs")
        if data.get('drugs'):
            print(f"   Sample drugs: {data['drugs'][:5]}")
    else:
        print(f"❌ Migraine Drugs API: {response.status_code}")
except Exception as e:
    print(f"❌ Error testing migraine drugs: {e}")

# Test asthma drugs
try:
    response = requests.get(f"{base_url}/api/drugs/asthma", timeout=5)
    if response.status_code == 200:
        data = response.json()
        print(f"✅ Asthma Drugs API: {data.get('count', 0)} drugs")
        if data.get('drugs'):
            print(f"   Sample drugs: {data['drugs'][:5]}")
    else:
        print(f"❌ Asthma Drugs API: {response.status_code}")
except Exception as e:
    print(f"❌ Error testing asthma drugs: {e}")

print("\n🎯 ISSUE DIAGNOSIS:")
print("=" * 50)
print("If the APIs above show drugs but AI doesn't, then:")
print("1. AI is detecting diseases but not matching drugs correctly")
print("2. The field mapping between AI and display is wrong")
print("3. The AI analysis function has a bug in drug matching")

print("\n🛠️ NEXT STEPS:")
print("=" * 50)
print("1. Check if APIs return drugs correctly")
print("2. Fix AI analysis function to use same logic as APIs")
print("3. Ensure drug recommendations are properly formatted")
print("4. Test AI through web interface")
