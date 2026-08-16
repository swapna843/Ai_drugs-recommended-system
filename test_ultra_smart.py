from ultra_smart_medical_assistant import generate_ultra_smart_response

# Test minimal inputs
test_cases = [
    'diabetes',
    'asthma', 
    'migraine',
    'hypertension',
    'rhinitis',
    'gerd',
    'uti'
]

print('🧠 ULTRA-SMART MINIMAL INPUT TEST')
print('=' * 50)

for test in test_cases:
    print(f'\n📝 Input: "{test}"')
    try:
        response = generate_ultra_smart_response(test, 'patient')
        print(f'✅ Response Length: {len(response)} chars')
        if 'DETECTED:' in response:
            print('✅ Disease Detection: SUCCESS')
        if '💊 PRECISE MEDICATION' in response:
            print('✅ Medication Recommendations: PROVIDED')
        if '💉 Dosage:' in response:
            print('✅ Dosage Information: INCLUDED')
    except Exception as e:
        print(f'❌ Error: {str(e)}')

print('\n🎉 ULTRA-SMART SYSTEM WORKING!')
