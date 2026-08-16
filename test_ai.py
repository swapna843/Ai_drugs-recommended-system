import requests
import json

# Test the AI recommender
url = "http://127.0.0.1:5000/patient/ai-recommender"
data = {
    "symptoms": "I have diabetes, thirsty, frequent urination, and blurry vision",
    "severity": "moderate",
    "duration": "few_days"
}

# First, we need to login to get a session
login_url = "http://127.0.0.1:5000/patient/login"
session = requests.Session()

# Try to login with patient credentials
login_data = {
    "username": "patient",
    "password": "patient123"
}

try:
    # Login first
    login_response = session.post(login_url, data=login_data)
    print(f"Login Status: {login_response.status_code}")
    
    # Then test AI recommender
    response = session.post(url, data=data)
    print(f"AI Recommender Status: {response.status_code}")
    
    if response.status_code == 200:
        result = response.json()
        print(f"AI Success: {result.get('success', False)}")
        print(f"Model Type: {result.get('model_type', 'Unknown')}")
        print(f"Confidence: {result.get('confidence', 0)}%")
        print(f"Conditions Detected: {result.get('conditions', [])}")
        print(f"Recommendations: {len(result.get('recommendations', []))}")
        
        # Print detailed condition info if available
        condition_info = result.get('condition_info', '')
        if condition_info:
            print(f"\nCondition Analysis Available: Yes")
            print(f"Disclaimer: {result.get('disclaimer', 'No disclaimer')}")
        else:
            print(f"\nCondition Analysis: No detailed info available")
    else:
        print(f"Error: {response.text}")
        
except Exception as e:
    print(f"Test Error: {e}")
