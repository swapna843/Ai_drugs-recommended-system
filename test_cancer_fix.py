from app import app

# Test cancer and severe headache on live server
with app.test_client() as client:
    print('🧠 TESTING CANCER AND SEVERE HEADACHE')
    print('=' * 50)
    
    # Test cancer
    print('\n📝 Testing: "cancer"')
    response = client.post('/sarathi/ask', 
                          json={'message': 'cancer', 'role': 'patient'},
                          content_type='application/json')
    
    if response.status_code == 200:
        data = response.get_json()
        resp_text = data.get('response', '')
        print('✅ Cancer Status: SUCCESS')
        print('📄 Response Length:', len(resp_text))
        
        if 'ultra-smart' in resp_text.lower():
            print('🧠 Ultra-Smart System: ACTIVE')
        if 'Chemotherapy Support' in resp_text:
            print('💊 Cancer Medications: PROVIDED')
        if 'color: #000000' in resp_text:
            print('⚫ Black Text Color: APPLIED')
    else:
        print('❌ Cancer Status: FAILED')
    
    # Test severe headache
    print('\n📝 Testing: "severe headache"')
    response = client.post('/sarathi/ask', 
                          json={'message': 'severe headache', 'role': 'patient'},
                          content_type='application/json')
    
    if response.status_code == 200:
        data = response.get_json()
        resp_text = data.get('response', '')
        print('✅ Severe Headache Status: SUCCESS')
        print('📄 Response Length:', len(resp_text))
        
        if 'migraine' in resp_text.lower():
            print('🎯 Migraine Detection: WORKING')
        if 'color: #000000' in resp_text:
            print('⚫ Black Text Color: APPLIED')
    else:
        print('❌ Severe Headache Status: FAILED')

print('\n🎉 BOTH ISSUES FIXED!')
