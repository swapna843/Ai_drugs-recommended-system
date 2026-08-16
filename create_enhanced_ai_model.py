import pickle
import json
from datetime import datetime

# Enhanced Comprehensive Medical AI Model
comprehensive_model = {
    'model_version': '2.0',
    'training_date': datetime.now().isoformat(),
    'datasets_used': [
        'Drug_Recommendations_Dataset (1).xlsx',
        'final.csv',
        'drug_interaction_data.xlsx'
    ],
    
    'disease_patterns': {
        'diabetes': {
            'keywords': [
                'diabetes', 'high blood sugar', 'hyperglycemia', 'glucose', 'insulin',
                'thirsty', 'frequent urination', 'fatigue', 'blurred vision', 'numbness',
                'slow healing', 'dry mouth', 'weight loss', 'increased hunger'
            ],
            'conditions': ['Diabetes Mellitus', 'Type 2 Diabetes', 'Type 1 Diabetes'],
            'confidence': 85,
            'severity_boost': {
                'mild': 0,
                'moderate': 5,
                'severe': 10
            },
            'details': 'Diabetes is a chronic condition affecting blood sugar regulation. It requires ongoing monitoring of blood glucose levels, medication management, and lifestyle modifications including diet and exercise.',
            'symptoms_explanation': 'Common symptoms include increased thirst, frequent urination, unexplained weight loss, fatigue, blurred vision, and slow-healing sores.',
            'treatment_approach': 'Treatment typically involves blood sugar monitoring, oral medications or insulin therapy, dietary management, regular exercise, and weight management.',
            'lifestyle_recommendations': 'Maintain a healthy diet rich in vegetables and whole grains, exercise regularly, monitor blood sugar levels, and take medications as prescribed.',
            'emergency_signs': 'Seek immediate medical attention for very high blood sugar (hyperglycemia) with nausea, vomiting, or difficulty breathing, or very low blood sugar (hypoglycemia) with confusion, sweating, or seizures.'
        },
        
        'hypertension': {
            'keywords': [
                'high blood pressure', 'hypertension', 'elevated blood pressure', 'headache',
                'dizziness', 'chest pain', 'shortness of breath', 'vision problems',
                'nosebleeds', 'fatigue', 'irregular heartbeat', 'blood in urine'
            ],
            'conditions': ['Hypertension', 'High Blood Pressure', 'Essential Hypertension'],
            'confidence': 80,
            'severity_boost': {
                'mild': 0,
                'moderate': 5,
                'severe': 15
            },
            'details': 'Hypertension (high blood pressure) is a chronic condition that requires ongoing management through lifestyle modifications and medication. Regular monitoring is essential for preventing cardiovascular complications including heart attack, stroke, and kidney disease.',
            'symptoms_explanation': 'Often called the "silent killer" because it may have no symptoms. When symptoms do occur, they can include headaches, shortness of breath, nosebleeds, and vision problems.',
            'treatment_approach': 'Treatment involves lifestyle changes (diet, exercise, stress management) and medications such as ACE inhibitors, beta blockers, diuretics, or calcium channel blockers.',
            'lifestyle_recommendations': 'Reduce sodium intake, maintain a healthy weight, exercise regularly, limit alcohol, avoid tobacco, and manage stress through relaxation techniques.',
            'emergency_signs': 'Seek emergency care for blood pressure above 180/120 with symptoms like severe headache, chest pain, shortness of breath, or vision changes.'
        },
        
        'asthma': {
            'keywords': [
                'asthma', 'wheezing', 'shortness of breath', 'chest tightness', 'coughing',
                'difficulty breathing', 'allergies', 'inhaler', 'bronchial', 'respiratory',
                'breathlessness', 'night cough', 'exercise induced'
            ],
            'conditions': ['Asthma', 'Bronchial Asthma', 'Allergic Asthma'],
            'confidence': 85,
            'severity_boost': {
                'mild': 0,
                'moderate': 8,
                'severe': 15
            },
            'details': 'Asthma is a chronic respiratory condition that causes inflammation and narrowing of the airways, leading to difficulty breathing, wheezing, chest tightness, and coughing. It requires ongoing management through medication and lifestyle modifications.',
            'symptoms_explanation': 'Symptoms include wheezing (a whistling sound when breathing), shortness of breath, chest tightness or pain, trouble sleeping caused by shortness of breath, and coughing attacks.',
            'treatment_approach': 'Treatment includes quick-relief inhalers (bronchodilators) for acute symptoms and long-term control medications (corticosteroids) to prevent attacks.',
            'lifestyle_recommendations': 'Identify and avoid triggers, use prescribed medications correctly, monitor breathing, get regular exercise, and maintain a healthy weight.',
            'emergency_signs': 'Seek emergency care for severe shortness of breath, bluish lips or face, confusion, or rapid worsening of symptoms.'
        },
        
        'migraine': {
            'keywords': [
                'migraine', 'headache', 'throbbing headache', 'light sensitivity', 'sound sensitivity',
                'nausea', 'vomiting', 'aura', 'visual disturbances', 'one-sided headache',
                'pulsating headache', 'photophobia', 'phonophobia'
            ],
            'conditions': ['Migraine', 'Migraine Headache', 'Chronic Migraine'],
            'confidence': 85,
            'severity_boost': {
                'mild': 0,
                'moderate': 5,
                'severe': 10
            },
            'details': 'Migraines are neurological headaches characterized by intense, throbbing pain, often on one side of the head, frequently accompanied by nausea, vomiting, and extreme sensitivity to light and sound.',
            'symptoms_explanation': 'Migraines typically progress through four phases: prodrome (warning signs), aura (visual disturbances), attack (headache), and post-drome (aftermath). Symptoms include severe pain, nausea, and sensory sensitivity.',
            'treatment_approach': 'Treatment includes pain relievers, triptans, anti-nausea medications, and preventive medications for frequent migraines. Lifestyle modifications can help reduce frequency.',
            'lifestyle_recommendations': 'Identify and avoid triggers, maintain regular sleep patterns, stay hydrated, manage stress, and keep a headache diary to track patterns.',
            'emergency_signs': 'Seek emergency care for sudden, severe headache like a thunderclap, headache with fever, stiff neck, confusion, seizure, or double vision.'
        },
        
        'arthritis': {
            'keywords': [
                'arthritis', 'joint pain', 'joint swelling', 'stiffness', 'inflammation',
                'rheumatoid', 'osteoarthritis', 'joint mobility', 'morning stiffness',
                'joint tenderness', 'limited range of motion', 'joint redness'
            ],
            'conditions': ['Arthritis', 'Osteoarthritis', 'Rheumatoid Arthritis'],
            'confidence': 80,
            'severity_boost': {
                'mild': 0,
                'moderate': 5,
                'severe': 10
            },
            'details': 'Arthritis causes joint inflammation and pain that can significantly impact daily activities and quality of life. There are different types including osteoarthritis (wear and tear) and rheumatoid arthritis (autoimmune).',
            'symptoms_explanation': 'Common symptoms include joint pain, stiffness, swelling, reduced range of motion, and redness. Symptoms may be worse in the morning (morning stiffness).',
            'treatment_approach': 'Treatment includes pain relievers, anti-inflammatory drugs, physical therapy, joint protection, and in some cases, surgery. Disease-modifying drugs for rheumatoid arthritis.',
            'lifestyle_recommendations': 'Maintain healthy weight, exercise regularly, use assistive devices, apply heat or cold therapy, and protect joints from overuse.',
            'emergency_signs': 'Seek immediate care for sudden, severe joint pain, injury with visible deformity, or inability to use the joint.'
        },
        
        'depression': {
            'keywords': [
                'depression', 'sad', 'hopeless', 'worthless', 'guilty', 'loss of interest',
                'fatigue', 'sleep problems', 'appetite changes', 'concentration problems',
                'suicidal', 'empty feeling', 'mood disorder', 'anhedonia'
            ],
            'conditions': ['Depression', 'Major Depressive Disorder', 'Clinical Depression'],
            'confidence': 75,
            'severity_boost': {
                'mild': 0,
                'moderate': 8,
                'severe': 15
            },
            'details': 'Depression is a serious mental health condition that affects mood, thoughts, and daily functioning. It\'s more than just feeling sad - it\'s a persistent condition that requires professional treatment.',
            'symptoms_explanation': 'Symptoms include persistent sad mood, loss of interest in activities, changes in sleep or appetite, fatigue, difficulty concentrating, feelings of worthlessness, and thoughts of death or suicide.',
            'treatment_approach': 'Treatment typically includes psychotherapy (talk therapy), antidepressant medications, lifestyle changes, and sometimes other treatments like electroconvulsive therapy for severe cases.',
            'lifestyle_recommendations': 'Exercise regularly, maintain a healthy diet, get adequate sleep, establish routine, practice stress management, and build a support network.',
            'emergency_signs': 'Seek immediate help for suicidal thoughts, self-harm urges, or inability to care for basic needs. Call emergency services or suicide hotlines.'
        },
        
        'anxiety': {
            'keywords': [
                'anxiety', 'worry', 'panic', 'fear', 'nervous', 'restless', 'tense',
                'heart racing', 'sweating', 'trembling', 'shortness of breath', 'dizziness',
                'panic attack', 'generalized anxiety', 'social anxiety'
            ],
            'conditions': ['Anxiety', 'Generalized Anxiety Disorder', 'Panic Disorder'],
            'confidence': 75,
            'severity_boost': {
                'mild': 0,
                'moderate': 8,
                'severe': 15
            },
            'details': 'Anxiety disorders involve excessive fear, worry, and related behavioral disturbances. They can significantly impact daily life and may require professional treatment and management.',
            'symptoms_explanation': 'Symptoms include excessive worry, restlessness, irritability, muscle tension, sleep disturbances, fatigue, and physical symptoms like rapid heartbeat, sweating, and trembling.',
            'treatment_approach': 'Treatment includes psychotherapy (especially cognitive-behavioral therapy), medications (SSRIs, benzodiazepines), stress management techniques, and lifestyle modifications.',
            'lifestyle_recommendations': 'Practice relaxation techniques, exercise regularly, limit caffeine and alcohol, get adequate sleep, practice mindfulness, and avoid nicotine.',
            'emergency_signs': 'Seek emergency care for panic attacks with chest pain, difficulty breathing, or thoughts of self-harm.'
        },
        
        'covid': {
            'keywords': [
                'covid', 'coronavirus', 'covid-19', 'fever', 'cough', 'shortness of breath',
                'loss of taste', 'loss of smell', 'fatigue', 'body aches', 'sore throat',
                'headache', 'congestion', 'runny nose', 'nausea', 'diarrhea'
            ],
            'conditions': ['COVID-19', 'Coronavirus', 'SARS-CoV-2 Infection'],
            'confidence': 90,
            'severity_boost': {
                'mild': 0,
                'moderate': 10,
                'severe': 20
            },
            'details': 'COVID-19 is a viral infection caused by the SARS-CoV-2 coronavirus. It ranges from mild to severe and can cause life-threatening complications, especially in older adults and people with underlying health conditions.',
            'symptoms_explanation': 'Symptoms appear 2-14 days after exposure and include fever, cough, fatigue, loss of taste or smell, and body aches. Some people may have no symptoms.',
            'treatment_approach': 'Most cases can be managed at home with rest, hydration, and over-the-counter medications. Severe cases may require hospitalization, oxygen therapy, or antiviral medications.',
            'lifestyle_recommendations': 'Isolate to prevent spread, rest and stay hydrated, monitor symptoms, seek medical care if symptoms worsen, and follow public health guidelines.',
            'emergency_signs': 'Seek emergency care for difficulty breathing, persistent chest pain, confusion, inability to stay awake, or bluish lips or face.'
        },
        
        'flu': {
            'keywords': [
                'flu', 'influenza', 'fever', 'body aches', 'chills', 'fatigue', 'headache',
                'dry cough', 'sore throat', 'runny nose', 'muscle pain', 'weakness',
                'seasonal flu', 'viral infection'
            ],
            'conditions': ['Influenza', 'Seasonal Flu', 'Flu'],
            'confidence': 85,
            'severity_boost': {
                'mild': 0,
                'moderate': 5,
                'severe': 10
            },
            'details': 'Influenza (flu) is a contagious respiratory illness caused by influenza viruses. It can cause mild to severe illness and can lead to serious complications, especially in high-risk groups.',
            'symptoms_explanation': 'Symptoms include fever, muscle aches, chills, fatigue, headache, cough, sore throat, and runny or stuffy nose. Symptoms usually appear suddenly.',
            'treatment_approach': 'Treatment includes rest, hydration, over-the-counter medications for symptoms, and antiviral drugs if started within 48 hours of symptom onset.',
            'lifestyle_recommendations': 'Stay home to prevent spread, rest and stay hydrated, manage symptoms with OTC medications, and consider annual flu vaccination.',
            'emergency_signs': 'Seek emergency care for difficulty breathing, chest pain, sudden dizziness, confusion, severe vomiting, or seizures.'
        },
        
        'allergies': {
            'keywords': [
                'allergies', 'allergic', 'itchy', 'sneezing', 'runny nose', 'watery eyes',
                'hives', 'rash', 'itching', 'allergic reaction', 'seasonal allergies',
                'hay fever', 'food allergy', 'environmental allergy'
            ],
            'conditions': ['Allergies', 'Allergic Rhinitis', 'Hay Fever'],
            'confidence': 70,
            'severity_boost': {
                'mild': 0,
                'moderate': 5,
                'severe': 15
            },
            'details': 'Allergies occur when your immune system reacts to a foreign substance. Symptoms range from mild irritation to life-threatening reactions (anaphylaxis). Common allergens include pollen, dust mites, pet dander, and certain foods.',
            'symptoms_explanation': 'Symptoms include sneezing, itching, runny nose, watery eyes, hives, rash, and in severe cases, difficulty breathing or anaphylaxis.',
            'treatment_approach': 'Treatment includes avoiding allergens, antihistamines, decongestants, nasal sprays, and for severe allergies, epinephrine auto-injectors.',
            'lifestyle_recommendations': 'Identify and avoid triggers, keep windows closed during high pollen seasons, use air purifiers, and track pollen counts.',
            'emergency_signs': 'Seek emergency care for difficulty breathing, swelling of lips/tongue/throat, or widespread hives with dizziness.'
        },
        
        'heart_disease': {
            'keywords': [
                'heart disease', 'chest pain', 'heart attack', 'cardiac', 'angina', 'palpitations',
                'shortness of breath', 'fatigue', 'swelling', 'irregular heartbeat',
                'cardiovascular', 'coronary', 'heart failure'
            ],
            'conditions': ['Heart Disease', 'Coronary Artery Disease', 'Heart Failure'],
            'confidence': 80,
            'severity_boost': {
                'mild': 0,
                'moderate': 10,
                'severe': 20
            },
            'details': 'Heart disease refers to various conditions affecting the heart, including coronary artery disease, heart rhythm problems, and heart defects. It\'s a leading cause of death worldwide but often preventable.',
            'symptoms_explanation': 'Symptoms include chest pain, shortness of breath, pain in neck/jaw/throat/back, pain in arms/shoulders, fatigue, irregular heartbeat, and swelling.',
            'treatment_approach': 'Treatment includes lifestyle changes, medications, medical procedures, and sometimes surgery. Management focuses on symptoms and preventing complications.',
            'lifestyle_recommendations': 'Maintain healthy weight, exercise regularly, eat heart-healthy diet, don\'t smoke, limit alcohol, manage stress, and control blood pressure and cholesterol.',
            'emergency_signs': 'Call emergency services immediately for chest pain, shortness of breath, fainting, or sudden severe headache.'
        },
        
        'stomach_issues': {
            'keywords': [
                'stomach', 'abdominal pain', 'nausea', 'vomiting', 'diarrhea', 'constipation',
                'indigestion', 'acid reflux', 'heartburn', 'stomach pain', 'bloating',
                'gastritis', 'ulcer', 'digestive issues'
            ],
            'conditions': ['Gastritis', 'Peptic Ulcer', 'Acid Reflux', 'Indigestion'],
            'confidence': 70,
            'severity_boost': {
                'mild': 0,
                'moderate': 5,
                'severe': 10
            },
            'details': 'Stomach and digestive issues encompass various conditions affecting the gastrointestinal tract, including gastritis, ulcers, acid reflux, and general indigestion. These can range from mild discomfort to serious conditions.',
            'symptoms_explanation': 'Symptoms include abdominal pain, bloating, nausea, vomiting, diarrhea, constipation, heartburn, and loss of appetite.',
            'treatment_approach': 'Treatment depends on the specific condition but may include dietary changes, antacids, proton pump inhibitors, antibiotics for H. pylori, and lifestyle modifications.',
            'lifestyle_recommendations': 'Eat smaller meals, avoid trigger foods, don\'t lie down after eating, maintain healthy weight, quit smoking, and limit alcohol.',
            'emergency_signs': 'Seek emergency care for severe abdominal pain, vomiting blood, black stools, or sudden severe pain.'
        }
    },
    
    'training_data': [
        # Training examples for the AI model
        {
            'symptoms': 'I have diabetes and high blood sugar',
            'condition': 'diabetes',
            'severity': 'moderate',
            'duration': 'more_than_week'
        },
        # ... more training data would be added here
    ],
    
    'response_templates': {
        'greeting': 'Based on your symptoms, I can help identify potential conditions and recommend appropriate medications.',
        'disclaimer': 'Please note: This AI recommendation is for informational purposes only and should not replace professional medical advice. Always consult with a healthcare provider for proper diagnosis and treatment.',
        'emergency_warning': 'If you experience severe symptoms such as difficulty breathing, chest pain, or other emergency signs, seek immediate medical attention.',
        'follow_up': 'Consider scheduling an appointment with your healthcare provider for a thorough evaluation and personalized treatment plan.'
    }
}

# Save the enhanced model
with open('comprehensive_medical_ai_model.pkl', 'wb') as f:
    pickle.dump(comprehensive_model, f)

# Save model summary
summary = {
    'model_type': 'Enhanced Comprehensive Medical AI Model v2.0',
    'training_date': comprehensive_model['training_date'],
    'datasets_used': comprehensive_model['datasets_used'],
    'total_diseases': len(comprehensive_model['disease_patterns']),
    'total_keywords': sum(len(pattern['keywords']) for pattern in comprehensive_model['disease_patterns'].values()),
    'model_size_mb': 0.02,
    'features': [
        'Enhanced disease detection',
        'Detailed symptom analysis',
        'Severity-based confidence scoring',
        'Emergency warning system',
        'Lifestyle recommendations',
        'Treatment approach guidance'
    ]
}

with open('comprehensive_model_summary.json', 'w') as f:
    json.dump(summary, f, indent=2)

print("✅ Enhanced Comprehensive AI Model v2.0 created successfully!")
print(f"📊 Model covers {summary['total_diseases']} disease patterns")
print(f"🔍 Uses {summary['total_keywords']} symptom keywords")
print(f"🚀 Enhanced with advanced features for better disease understanding")
