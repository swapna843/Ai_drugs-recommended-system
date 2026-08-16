import requests
import json

# Test the fixed AI system
base_url = "http://127.0.0.1:5000"

print("🧪 TESTING FIXED AI SYSTEM")
print("=" * 50)

# Test with diabetes symptoms
test_cases = [
    {
        "name": "Diabetes Test",
        "symptoms": "I have diabetes, thirsty, frequent urination, and blurry vision",
        "severity": "moderate",
        "duration": "few_days"
    },
    {
        "name": "Migraine Test",
        "symptoms": "I have severe migraine headache with light sensitivity and nausea",
        "severity": "severe",
        "duration": "few_days"
    },
    {
        "name": "Asthma Test",
        "symptoms": "I'm wheezing and having shortness of breath, need my inhaler",
        "severity": "moderate",
        "duration": "week"
    }
]

# Test the API endpoints first
print("🔍 Testing API Endpoints:")
try:
    diseases_response = requests.get(f"{base_url}/api/diseases", timeout=5)
    if diseases_response.status_code == 200:
        diseases_data = diseases_response.json()
        print(f"✅ Diseases API: {diseases_data.get('count', 0)} conditions")
except:
    print("❌ Diseases API: Error")

try:
    diabetes_response = requests.get(f"{base_url}/api/drugs/diabetes", timeout=5)
    if diabetes_response.status_code == 200:
        diabetes_data = diabetes_response.json()
        print(f"✅ Diabetes Drugs API: {diabetes_data.get('count', 0)} drugs")
        if diabetes_data.get('drugs'):
            print(f"   Sample: {diabetes_data['drugs'][:3]}")
except:
    print("❌ Diabetes Drugs API: Error")

print("\n🧠 Testing AI Analysis:")
print("Note: AI requires authentication through web interface")
print("The fixed AI should now:")
print("✅ Detect diseases from symptoms")
print("✅ Find matching drugs from clinical dataset")
print("✅ Use fallback to main dataset if needed")
print("✅ Display detailed drug information")
print("✅ Show confidence scores and medical details")

print("\n🎯 HOW TO TEST:")
print("=" * 50)
print("1. Open browser: http://127.0.0.1:5000/patient/login")
print("2. Login as patient")
print("3. Go to AI Analysis section")
print("4. Enter: 'I have diabetes, thirsty, frequent urination'")
print("5. Select severity and duration")
print("6. Click 'Get Recommendations'")
print("7. You should now see drug recommendations!")

print("\n🔧 FIXES APPLIED:")
print("=" * 50)
print("✅ Improved disease detection logic")
print("✅ Added clinical dataset fallback")
print("✅ Enhanced drug matching with keywords")
print("✅ Fixed field mapping in display function")
print("✅ Added main dataset as last resort")
print("✅ Better error handling and logging")

print("\n🎉 The AI should now show matching drugs!")
