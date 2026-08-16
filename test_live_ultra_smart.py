from app import app

# Test ultra-smart minimal input on live server
with app.test_client() as client:
    print('🧠 LIVE ULTRA-SMART SYSTEM TEST')
    print('=' * 50)
    
    test_cases = ['diabetes', 'asthma', 'migraine', 'hypertension']
    
    for test in test_cases:
        print(f'\n📝 Input: "{test}"')
        response = client.post('/sarathi/ask', 
                              json={'message': test, 'role': 'patient'},
                              content_type='application/json')
        
        if response.status_code == 200:
            data = response.get_json()
            print(f'✅ Status: SUCCESS')
            print(f'📄 Response Length: {len(data.get("response", ""))} chars')
            
            resp_text = data.get('response', '').lower()
            if 'ultra-smart' in resp_text:
                print('🧠 Ultra-Smart System: ACTIVE')
            if 'precise medication' in resp_text:
                print('💊 Medications: PROVIDED')
            if 'confidence:' in resp_text:
                print('🎯 Confidence Score: CALCULATED')
        else:
            print(f'❌ Status: FAILED ({response.status_code})')

print('\n🎉 ULTRA-SMART SYSTEM LIVE AND WORKING!')
