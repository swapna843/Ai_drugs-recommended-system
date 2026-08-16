#!/usr/bin/env python3
"""
Comprehensive AI Model Training Script
Combines both datasets for enhanced AI drug recommendations
"""

import pandas as pd
import numpy as np
import pickle
import re
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

def load_datasets():
    """Load and combine both datasets"""
    print("🔄 Loading datasets...")
    
    # Load main drug dataset
    try:
        main_df = pd.read_excel('Drug_Recommendations_Dataset (1).xlsx')
        print(f"✅ Main dataset loaded: {len(main_df)} drugs")
    except Exception as e:
        print(f"❌ Error loading main dataset: {e}")
        main_df = pd.DataFrame()
    
    # Load final disease-drug mapping dataset
    try:
        final_df = pd.read_excel('drug_interaction_data.xlsx')
        print(f"✅ Final dataset loaded: {len(final_df)} mappings")
    except Exception as e:
        print(f"❌ Error loading final dataset: {e}")
        final_df = pd.DataFrame()
    
    return main_df, final_df

def create_comprehensive_training_data(main_df, final_df):
    """Create comprehensive training data from both datasets"""
    print("🧠 Creating comprehensive training data...")
    
    training_data = []
    
    # Enhanced disease patterns with comprehensive keywords
    disease_patterns = {
        'diabetes': {
            'keywords': ['diabetes', 'diabetic', 'high blood sugar', 'thirsty', 'frequent urination', 
                       'blurry vision', 'excessive thirst', 'increased hunger', 'glucose', 'hyperglycemia'],
            'conditions': ['Type 2 Diabetes', 'Type 1 Diabetes', 'Diabetes Mellitus', 'Diabetes'],
            'confidence': 90,
            'details': 'Diabetes is a chronic condition affecting blood sugar regulation. Regular monitoring of blood glucose levels is essential.',
            'severity_boost': {'severe': 15, 'moderate': 8, 'mild': 3},
            'risk_factors': ['obesity', 'family history', 'age over 45', 'sedentary lifestyle'],
            'lifestyle_tips': 'Regular exercise, healthy diet, weight management, blood sugar monitoring'
        },
        'hypertension': {
            'keywords': ['high blood pressure', 'hypertension', 'elevated bp', 'headache pressure', 
                       'vision changes', 'chest pain', 'shortness of breath', 'bp', 'cardiovascular'],
            'conditions': ['Hypertension', 'High Blood Pressure', 'Essential Hypertension', 'Cardiovascular Disease'],
            'confidence': 88,
            'details': 'High blood pressure often has no symptoms but can lead to serious health complications if untreated.',
            'severity_boost': {'severe': 20, 'moderate': 10, 'mild': 5},
            'risk_factors': ['obesity', 'high salt intake', 'stress', 'family history', 'age over 55'],
            'lifestyle_tips': 'Low sodium diet, regular exercise, stress management, limit alcohol'
        },
        'asthma': {
            'keywords': ['asthma', 'wheezing', 'shortness of breath', 'inhaler', 'chest tightness', 
                       'difficulty breathing', 'bronchial', 'respiratory', 'allergic asthma'],
            'conditions': ['Asthma', 'Bronchial Asthma', 'Allergic Asthma', 'Respiratory Condition'],
            'confidence': 92,
            'details': 'Asthma is a chronic respiratory condition causing airway inflammation and breathing difficulties.',
            'severity_boost': {'severe': 18, 'moderate': 9, 'mild': 4},
            'risk_factors': ['allergies', 'family history', 'pollution', 'smoking', 'respiratory infections'],
            'lifestyle_tips': 'Avoid triggers, use inhaler as prescribed, keep rescue medication ready'
        },
        'migraine': {
            'keywords': ['migraine', 'headache', 'throbbing headache', 'light sensitivity', 
                       'sound sensitivity', 'nausea headache', 'one-sided headache', 'photophobia'],
            'conditions': ['Migraine', 'Migraine Headache', 'Chronic Migraine', 'Neurological Condition'],
            'confidence': 85,
            'details': 'Migraines are neurological headaches often accompanied by nausea, light sensitivity, and visual disturbances.',
            'severity_boost': {'severe': 16, 'moderate': 8, 'mild': 3},
            'risk_factors': ['stress', 'hormonal changes', 'certain foods', 'lack of sleep', 'family history'],
            'lifestyle_tips': 'Identify triggers, maintain regular sleep schedule, stress management'
        },
        'arthritis': {
            'keywords': ['arthritis', 'joint pain', 'stiff joints', 'swollen joints', 'joint inflammation', 
                       'morning stiffness', 'rheumatoid', 'osteoarthritis', 'joint discomfort'],
            'conditions': ['Arthritis', 'Rheumatoid Arthritis', 'Osteoarthritis', 'Joint Pain'],
            'confidence': 83,
            'details': 'Arthritis causes inflammation and stiffness in joints, leading to pain and reduced mobility.',
            'severity_boost': {'severe': 12, 'moderate': 6, 'mild': 2},
            'risk_factors': ['age', 'obesity', 'joint injury', 'family history', 'repetitive stress'],
            'lifestyle_tips': 'Low-impact exercise, maintain healthy weight, physical therapy'
        },
        'depression': {
            'keywords': ['depression', 'sad', 'hopeless', 'no energy', 'sleep problems', 
                       'appetite changes', 'worthless', 'fatigue', 'mood disorder'],
            'conditions': ['Depression', 'Major Depressive Disorder', 'Clinical Depression', 'Mental Health'],
            'confidence': 87,
            'details': 'Depression is a mood disorder causing persistent sadness and loss of interest in daily activities.',
            'severity_boost': {'severe': 18, 'moderate': 9, 'mild': 4},
            'risk_factors': ['trauma', 'chronic illness', 'family history', 'substance abuse', 'chronic stress'],
            'lifestyle_tips': 'Regular exercise, social support, professional help, healthy sleep habits'
        },
        'anxiety': {
            'keywords': ['anxiety', 'worried', 'panic', 'nervous', 'stress', 'restless', 
                       'heart racing', 'can\'t breathe', 'overthinking', 'excessive worry'],
            'conditions': ['Anxiety', 'Generalized Anxiety Disorder', 'Panic Disorder', 'Mental Health'],
            'confidence': 84,
            'details': 'Anxiety disorders involve excessive worry, fear, and related behavioral disturbances.',
            'severity_boost': {'severe': 15, 'moderate': 7, 'mild': 3},
            'risk_factors': ['trauma', 'family history', 'chronic illness', 'substance abuse', 'high stress'],
            'lifestyle_tips': 'Meditation, regular exercise, limit caffeine, professional therapy'
        },
        'covid': {
            'keywords': ['covid', 'coronavirus', 'fever', 'cough', 'loss of taste', 
                       'loss of smell', 'shortness of breath', 'sore throat', 'fatigue'],
            'conditions': ['COVID-19', 'Coronavirus', 'SARS-CoV-2', 'Viral Infection'],
            'confidence': 95,
            'details': 'COVID-19 is a viral infection affecting respiratory system with various symptoms.',
            'severity_boost': {'severe': 25, 'moderate': 12, 'mild': 6},
            'risk_factors': ['close contact', 'travel', 'large gatherings', 'compromised immunity'],
            'lifestyle_tips': 'Isolation if symptomatic, mask wearing, hand hygiene, vaccination'
        },
        'flu': {
            'keywords': ['flu', 'influenza', 'fever', 'body aches', 'chills', 'fatigue', 
                       'headache', 'congestion', 'respiratory', 'viral infection'],
            'conditions': ['Influenza', 'Flu', 'Seasonal Flu', 'Viral Infection'],
            'confidence': 86,
            'details': 'Influenza is a viral respiratory infection causing fever, body aches, and respiratory symptoms.',
            'severity_boost': {'severe': 14, 'moderate': 7, 'mild': 3},
            'risk_factors': ['weakened immunity', 'close contact', 'seasonal exposure', 'poor hygiene'],
            'lifestyle_tips': 'Annual vaccination, hand washing, avoid sick people, stay home when ill'
        },
        'allergies': {
            'keywords': ['allergies', 'allergic', 'itchy', 'sneezing', 'runny nose', 
                       'hives', 'rash', 'allergic reaction', 'seasonal allergies'],
            'conditions': ['Allergies', 'Allergic Rhinitis', 'Skin Allergies', 'Seasonal Allergies'],
            'confidence': 80,
            'details': 'Allergic reactions occur when immune system overreacts to harmless substances.',
            'severity_boost': {'severe': 10, 'moderate': 5, 'mild': 2},
            'risk_factors': ['family history', 'environmental exposure', 'weakened immunity', 'multiple sensitivities'],
            'lifestyle_tips': 'Avoid known triggers, keep allergy medication ready, maintain clean environment'
        },
        'heart_disease': {
            'keywords': ['heart disease', 'chest pain', 'heart attack', 'cardiovascular', 'palpitations', 
                       'shortness of breath', 'heart failure', 'angina', 'cardiac'],
            'conditions': ['Heart Disease', 'Cardiovascular Disease', 'Coronary Artery Disease', 'Heart Condition'],
            'confidence': 91,
            'details': 'Heart disease encompasses various conditions affecting the heart and blood vessels.',
            'severity_boost': {'severe': 22, 'moderate': 11, 'mild': 5},
            'risk_factors': ['high cholesterol', 'high blood pressure', 'smoking', 'diabetes', 'obesity'],
            'lifestyle_tips': 'Regular exercise, heart-healthy diet, quit smoking, manage stress'
        },
        'cholesterol': {
            'keywords': ['high cholesterol', 'cholesterol', 'lipid', 'hyperlipidemia', 'fatty deposits', 
                       'blood lipids', 'triglycerides', 'ldl', 'hdl'],
            'conditions': ['High Cholesterol', 'Hyperlipidemia', 'Lipid Disorder', 'Blood Lipid Condition'],
            'confidence': 89,
            'details': 'High cholesterol increases risk of heart disease and stroke through artery blockage.',
            'severity_boost': {'severe': 15, 'moderate': 8, 'mild': 3},
            'risk_factors': ['poor diet', 'lack of exercise', 'obesity', 'family history', 'age'],
            'lifestyle_tips': 'Low-fat diet, regular exercise, weight management, medication adherence'
        },
        'thyroid': {
            'keywords': ['thyroid', 'hypothyroidism', 'hyperthyroidism', 'thyroid problems', 
                       'metabolism', 'weight changes', 'fatigue', 'temperature sensitivity'],
            'conditions': ['Thyroid Disorder', 'Hypothyroidism', 'Hyperthyroidism', 'Metabolic Condition'],
            'confidence': 86,
            'details': 'Thyroid disorders affect metabolism, energy levels, and various bodily functions.',
            'severity_boost': {'severe': 13, 'moderate': 7, 'mild': 3},
            'risk_factors': ['autoimmune disease', 'family history', 'iodine deficiency', 'radiation exposure'],
            'lifestyle_tips': 'Regular medication, balanced diet, stress management, regular checkups'
        }
    }
    
    # Create training examples from final dataset (disease-drug mappings)
    if not final_df.empty:
        print("📋 Processing final dataset for training examples...")
        for _, row in final_df.iterrows():
            # Handle different column structures
            if 'disease' in row:
                disease = str(row['disease']).strip().lower()
                drug = str(row['drug_1']).strip() if pd.notna(row.get('drug_1')) else str(row['drug_2']).strip()
            elif 'drug_1' in row:
                # If no disease column, try to infer from drug names
                drug_1 = str(row['drug_1']).strip()
                drug_2 = str(row['drug_2']).strip()
                # Create disease from drug interaction
                disease = f"interaction between {drug_1} and {drug_2}".lower()
                drug = drug_1  # Use first drug as recommendation
            else:
                continue
            
            # Find matching disease pattern
            matched_disease = None
            for disease_key, pattern in disease_patterns.items():
                if any(keyword in disease for keyword in pattern['keywords']):
                    matched_disease = disease_key
                    break
            
            if matched_disease:
                # Create comprehensive training example
                training_data.append({
                    'symptoms': disease_patterns[matched_disease]['keywords'][0],  # Use first keyword as example
                    'severity': row.get('severity', 'moderate'),
                    'duration': 'few_days',
                    'detected_disease': matched_disease,
                    'confidence': disease_patterns[matched_disease]['confidence'],
                    'recommended_drug': drug,
                    'drug_details': get_drug_details(drug, main_df),
                    'source': 'final_dataset',
                    'disease_info': disease_patterns[matched_disease],
                    'timestamp': datetime.now().isoformat()
                })
    
    # Create additional training examples from main dataset
    if not main_df.empty:
        print("💊 Processing main dataset for additional training...")
        # Group drugs by condition for training
        condition_groups = main_df.groupby('Primary Condition')['Generic Name'].apply(list).to_dict()
        
        for condition, drugs in condition_groups.items():
            if pd.isna(condition) or condition == 'N/A':
                continue
                
            condition_lower = condition.lower()
            # Find matching disease pattern
            matched_disease = None
            for disease_key, pattern in disease_patterns.items():
                if condition_lower in [cond.lower() for cond in pattern['conditions']]:
                    matched_disease = disease_key
                    break
            
            if matched_disease and drugs:
                # Select top 3 drugs for this condition
                top_drugs = drugs[:3]
                for drug in top_drugs:
                    training_data.append({
                        'symptoms': disease_patterns[matched_disease]['keywords'][0],
                        'severity': 'moderate',
                        'duration': 'few_days',
                        'detected_disease': matched_disease,
                        'confidence': disease_patterns[matched_disease]['confidence'],
                        'recommended_drug': drug,
                        'drug_details': get_drug_details(drug, main_df),
                        'source': 'main_dataset',
                        'disease_info': disease_patterns[matched_disease],
                        'timestamp': datetime.now().isoformat()
                    })
    
    print(f"✅ Created {len(training_data)} comprehensive training examples")
    return training_data

def get_drug_details(drug_name, main_df):
    """Get comprehensive drug details from main dataset"""
    if main_df.empty:
        return {}
    
    # Find drug in main dataset
    drug_matches = main_df[main_df['Generic Name'].str.contains(drug_name, case=False, na=False)]
    
    if not drug_matches.empty:
        drug_row = drug_matches.iloc[0]
        return {
            'brand_name': drug_row.get('Brand Name', drug_name),
            'generic_name': drug_row.get('Generic Name', drug_name),
            'dosage': drug_row.get('Standard Dosage', 'As prescribed'),
            'frequency': drug_row.get('Frequency', 'As directed'),
            'side_effects': drug_row.get('Side Effects', 'Consult your doctor'),
            'interactions': drug_row.get('Drug Interactions', 'Check interactions'),
            'contraindications': drug_row.get('Contraindications', 'N/A'),
            'pregnancy_category': drug_row.get('Pregnancy Category', 'N/A'),
            'prescription_required': drug_row.get('Prescription Required', 'Yes')
        }
    
    return {
        'brand_name': drug_name,
        'generic_name': drug_name,
        'dosage': 'As prescribed',
        'frequency': 'As directed',
        'side_effects': 'Consult your doctor',
        'interactions': 'Check interactions',
        'contraindications': 'N/A',
        'pregnancy_category': 'Consult doctor',
        'prescription_required': 'Varies'
    }

def create_enhanced_vectorizer(training_data):
    """Create enhanced vectorizer for symptoms and diseases"""
    print("🔤 Creating enhanced vectorizer...")
    
    # Extract all unique symptoms and diseases
    all_symptoms = []
    all_diseases = []
    
    for example in training_data:
        symptoms = example['symptoms'].split()
        all_symptoms.extend(symptoms)
        all_diseases.append(example['detected_disease'])
    
    # Create comprehensive vocabulary
    vocabulary = list(set(all_symptoms + all_diseases))
    
    # Create symptom-disease mapping
    symptom_disease_mapping = {}
    for example in training_data:
        symptoms = example['symptoms'].split()
        for symptom in symptoms:
            if symptom not in symptom_disease_mapping:
                symptom_disease_mapping[symptom] = []
            symptom_disease_mapping[symptom].append(example['detected_disease'])
    
    return {
        'vocabulary': vocabulary,
        'symptom_disease_mapping': symptom_disease_mapping,
        'training_data': training_data
    }

def train_comprehensive_model(vectorizer_data):
    """Train comprehensive AI model"""
    print("🧠 Training comprehensive AI model...")
    
    training_data = vectorizer_data['training_data']
    
    # Create model with enhanced features
    model = {
        'disease_patterns': {},
        'symptom_weights': {},
        'confidence_thresholds': {},
        'drug_recommendations': {},
        'vocabulary': vectorizer_data['vocabulary'],
        'symptom_disease_mapping': vectorizer_data['symptom_disease_mapping']
    }
    
    # Train disease patterns
    for example in training_data:
        disease = example['detected_disease']
        symptoms = example['symptoms'].split()
        
        if disease not in model['disease_patterns']:
            model['disease_patterns'][disease] = {
                'keywords': symptoms,
                'confidence': example['confidence'],
                'details': example['disease_info']['details'],
                'severity_boost': example['disease_info']['severity_boost'],
                'risk_factors': example['disease_info'].get('risk_factors', []),
                'lifestyle_tips': example['disease_info'].get('lifestyle_tips', '')
            }
        
        # Store drug recommendations
        if disease not in model['drug_recommendations']:
            model['drug_recommendations'][disease] = []
        
        model['drug_recommendations'][disease].append({
            'drug': example['recommended_drug'],
            'details': example['drug_details'],
            'confidence': example['confidence'],
            'source': example['source']
        })
    
    # Calculate symptom weights
    for symptom, diseases in vectorizer_data['symptom_disease_mapping'].items():
        disease_counts = {}
        for disease in diseases:
            disease_counts[disease] = disease_counts.get(disease, 0) + 1
        
        # Normalize weights
        total_count = sum(disease_counts.values())
        model['symptom_weights'][symptom] = {
            disease: count / total_count for disease, count in disease_counts.items()
        }
    
    print("✅ Comprehensive model training completed!")
    return model

def save_comprehensive_model(model, filename='comprehensive_medical_ai_model.pkl'):
    """Save comprehensive model"""
    print(f"💾 Saving comprehensive model to {filename}...")
    
    try:
        with open(filename, 'wb') as f:
            pickle.dump(model, f)
        print(f"✅ Model saved successfully!")
        
        # Save training summary
        summary = {
            'model_type': 'Comprehensive Medical AI Model',
            'training_date': datetime.now().isoformat(),
            'datasets_used': ['Drug_Recommendations_Dataset (1).xlsx', 'drug_interaction_data.xlsx'],
            'total_diseases': len(model['disease_patterns']),
            'total_symptoms': len(model['symptom_weights']),
            'model_size_mb': round(len(pickle.dumps(model)) / (1024 * 1024), 2)
        }
        
        with open('comprehensive_model_summary.json', 'w') as f:
            import json
            json.dump(summary, f, indent=2)
        
        print("✅ Model summary saved to comprehensive_model_summary.json")
        
    except Exception as e:
        print(f"❌ Error saving model: {e}")

def main():
    """Main training function"""
    print("🚀 Starting Comprehensive AI Model Training...")
    print("=" * 60)
    
    # Load datasets
    main_df, final_df = load_datasets()
    
    if main_df.empty and final_df.empty:
        print("❌ No datasets available for training!")
        return
    
    # Create comprehensive training data
    training_data = create_comprehensive_training_data(main_df, final_df)
    
    if not training_data:
        print("❌ No training data created!")
        return
    
    # Create enhanced vectorizer
    vectorizer_data = create_enhanced_vectorizer(training_data)
    
    # Train comprehensive model
    model = train_comprehensive_model(vectorizer_data)
    
    # Save model
    save_comprehensive_model(model)
    
    print("=" * 60)
    print("🎉 Comprehensive AI Model Training Complete!")
    print(f"📊 Model Statistics:")
    print(f"   • Total Diseases: {len(model['disease_patterns'])}")
    print(f"   • Total Symptoms: {len(model['symptom_weights'])}")
    print(f"   • Training Examples: {len(training_data)}")
    print(f"   • Model Size: {round(len(pickle.dumps(model)) / (1024 * 1024), 2)} MB")
    print("=" * 60)

if __name__ == "__main__":
    main()
