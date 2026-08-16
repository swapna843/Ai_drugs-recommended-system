#!/usr/bin/env python3
"""
Excel Data Generator for AI Model Training
"""

import pandas as pd
import json

def create_medical_training_data():
    """Create comprehensive medical training data for AI model"""
    
    # Create comprehensive dataset for AI training
    data = {
        'symptoms': [],
        'condition': [],
        'severity': [],
        'duration': [],
        'recommended_drug': [],
        'dosage': [],
        'usage': [],
        'caution': [],
        'side_effects': [],
        'drug_category': [],
        'alternative_drugs': [],
        'emergency_level': [],
        'age_group': [],
        'gender_specific': [],
        'lifestyle_factors': []
    }
    
    # Headache conditions
    headache_data = [
        {
            'symptoms': 'headache, mild pain, forehead pressure',
            'condition': 'Tension Headache',
            'severity': 'mild',
            'duration': 'few_hours',
            'recommended_drug': 'Paracetamol (Acetaminophen)',
            'dosage': '500mg tablets',
            'usage': 'Take 1-2 tablets every 4-6 hours as needed',
            'caution': 'Do not exceed 4g in 24 hours',
            'side_effects': 'Rare liver damage with overdose',
            'drug_category': 'Analgesic',
            'alternative_drugs': 'Ibuprofen, Aspirin',
            'emergency_level': 'low',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'stress, lack of sleep'
        },
        {
            'symptoms': 'migraine, throbbing pain, light sensitivity',
            'condition': 'Migraine',
            'severity': 'moderate',
            'duration': 'few_hours_to_days',
            'recommended_drug': 'Sumatriptan',
            'dosage': '100mg tablets',
            'usage': 'Take at onset of migraine, max 2 per day',
            'caution': 'Only for migraine headaches',
            'side_effects': 'Dizziness, drowsiness, chest tightness',
            'drug_category': 'Triptan',
            'alternative_drugs': 'Excedrin Migraine, Rizatriptan',
            'emergency_level': 'medium',
            'age_group': 'adult',
            'gender_specific': 'female_more_common',
            'lifestyle_factors': 'hormonal changes, stress'
        },
        {
            'symptoms': 'severe headache, vision changes, nausea',
            'condition': 'Severe Migraine',
            'severity': 'severe',
            'duration': 'hours_to_days',
            'recommended_drug': 'Emergency Medical Care',
            'dosage': 'N/A - Seek immediate medical attention',
            'usage': 'Go to emergency room immediately',
            'caution': 'May be sign of serious condition',
            'side_effects': 'N/A',
            'drug_category': 'Emergency',
            'alternative_drugs': 'N/A',
            'emergency_level': 'high',
            'age_group': 'all',
            'gender_specific': 'all',
            'lifestyle_factors': 'high blood pressure, neurological issues'
        }
    ]
    
    # Fever conditions
    fever_data = [
        {
            'symptoms': 'fever, body temperature 38°C, chills',
            'condition': 'Mild Fever',
            'severity': 'mild',
            'duration': 'one_to_three_days',
            'recommended_drug': 'Paracetamol (Acetaminophen)',
            'dosage': '500mg tablets',
            'usage': 'Take 1-2 tablets every 4-6 hours for fever',
            'caution': 'Do not exceed 4g in 24 hours',
            'side_effects': 'Rare liver damage with overdose',
            'drug_category': 'Antipyretic',
            'alternative_drugs': 'Ibuprofen, Aspirin',
            'emergency_level': 'low',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'infection, inflammation'
        },
        {
            'symptoms': 'high fever 39°C, body aches, sweating',
            'condition': 'High Fever',
            'severity': 'moderate',
            'duration': 'two_to_five_days',
            'recommended_drug': 'Ibuprofen',
            'dosage': '400mg tablets',
            'usage': 'Take 1 tablet every 6-8 hours with food',
            'caution': 'Take with food to avoid stomach upset',
            'side_effects': 'Stomach irritation, dizziness',
            'drug_category': 'NSAID',
            'alternative_drugs': 'Paracetamol, Aspirin',
            'emergency_level': 'medium',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'bacterial infection, viral infection'
        }
    ]
    
    # Cough conditions
    cough_data = [
        {
            'symptoms': 'dry cough, throat irritation, no mucus',
            'condition': 'Dry Cough',
            'severity': 'mild',
            'duration': 'few_days',
            'recommended_drug': 'Dextromethorphan Syrup',
            'dosage': '10mg per 5ml',
            'usage': 'Take 10ml every 6-8 hours',
            'caution': 'Do not use for chronic cough',
            'side_effects': 'Dizziness, drowsiness',
            'drug_category': 'Antitussive',
            'alternative_drugs': 'Bromhexine, Benadryl',
            'emergency_level': 'low',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'allergies, dry air'
        },
        {
            'symptoms': 'wet cough, mucus production, chest congestion',
            'condition': 'Productive Cough',
            'severity': 'moderate',
            'duration': 'week_or_more',
            'recommended_drug': 'Guaifenesin Tablets',
            'dosage': '200mg tablets',
            'usage': 'Take 1 tablet every 4 hours',
            'caution': 'Drink plenty of water',
            'side_effects': 'Nausea, vomiting',
            'drug_category': 'Expectorant',
            'alternative_drugs': 'Bromhexine, Mucinex',
            'emergency_level': 'low',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'respiratory infection, smoking'
        }
    ]
    
    # Cold conditions
    cold_data = [
        {
            'symptoms': 'runny nose, sneezing, watery eyes',
            'condition': 'Common Cold',
            'severity': 'mild',
            'duration': 'few_days_to_week',
            'recommended_drug': 'Loratadine',
            'dosage': '10mg tablets',
            'usage': 'Take 1 tablet daily',
            'caution': 'May cause drowsiness',
            'side_effects': 'Dry mouth, dizziness',
            'drug_category': 'Antihistamine',
            'alternative_drugs': 'Cetirizine, Fexofenadine',
            'emergency_level': 'low',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'viral infection, allergies'
        },
        {
            'symptoms': 'stuffy nose, sinus pressure, headache',
            'condition': 'Nasal Congestion',
            'severity': 'moderate',
            'duration': 'few_days_to_week',
            'recommended_drug': 'Phenylephrine',
            'dosage': '10mg tablets',
            'usage': 'Take 1 tablet every 4 hours',
            'caution': 'Do not use if you have high blood pressure',
            'side_effects': 'Increased heart rate, anxiety',
            'drug_category': 'Decongestant',
            'alternative_drugs': 'Pseudoephedrine, Oxymetazoline',
            'emergency_level': 'low',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'allergies, sinus infection'
        }
    ]
    
    # Body pain conditions
    body_pain_data = [
        {
            'symptoms': 'muscle pain, body aches, physical exertion',
            'condition': 'Muscle Pain',
            'severity': 'mild_to_moderate',
            'duration': 'few_days',
            'recommended_drug': 'Ibuprofen',
            'dosage': '400mg tablets',
            'usage': 'Take 1 tablet every 6-8 hours with food',
            'caution': 'Do not use if you have stomach ulcers',
            'side_effects': 'Stomach irritation, dizziness',
            'drug_category': 'NSAID',
            'alternative_drugs': 'Naproxen, Diclofenac',
            'emergency_level': 'low',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'exercise, injury, inflammation'
        },
        {
            'symptoms': 'joint pain, stiffness, chronic pain',
            'condition': 'Arthritis Pain',
            'severity': 'moderate',
            'duration': 'chronic',
            'recommended_drug': 'Diclofenac',
            'dosage': '50mg tablets',
            'usage': 'Take 1 tablet every 8 hours',
            'caution': 'Do not use long-term without medical supervision',
            'side_effects': 'Stomach ulcers, kidney problems',
            'drug_category': 'NSAID',
            'alternative_drugs': 'Naproxen, Celecoxib',
            'emergency_level': 'medium',
            'age_group': 'adult',
            'gender_specific': 'female_more_common',
            'lifestyle_factors': 'aging, autoimmune conditions'
        }
    ]
    
    # Stomach conditions
    stomach_data = [
        {
            'symptoms': 'stomach ache, indigestion, acid reflux',
            'condition': 'Acid Indigestion',
            'severity': 'mild',
            'duration': 'few_hours_to_days',
            'recommended_drug': 'Antacid',
            'dosage': '400mg tablets',
            'usage': 'Take 1 tablet after meals',
            'caution': 'Consult doctor for persistent symptoms',
            'side_effects': 'Constipation, diarrhea',
            'drug_category': 'Antacid',
            'alternative_drugs': 'Omeprazole, Ranitidine',
            'emergency_level': 'low',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'diet, stress, spicy foods'
        },
        {
            'symptoms': 'heartburn, chest burning, acid taste',
            'condition': 'GERD',
            'severity': 'moderate',
            'duration': 'chronic',
            'recommended_drug': 'Omeprazole',
            'dosage': '20mg capsules',
            'usage': 'Take 1 capsule daily before breakfast',
            'caution': 'Long-term use requires medical supervision',
            'side_effects': 'Headache, diarrhea',
            'drug_category': 'PPI',
            'alternative_drugs': 'Ranitidine, Esomeprazole',
            'emergency_level': 'medium',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'diet, obesity, pregnancy'
        }
    ]
    
    # Allergy conditions
    allergy_data = [
        {
            'symptoms': 'itchy eyes, sneezing, runny nose',
            'condition': 'Seasonal Allergies',
            'severity': 'mild_to_moderate',
            'duration': 'seasonal',
            'recommended_drug': 'Cetirizine',
            'dosage': '10mg tablets',
            'usage': 'Take 1 tablet daily',
            'caution': 'May cause drowsiness',
            'side_effects': 'Dry mouth, drowsiness',
            'drug_category': 'Antihistamine',
            'alternative_drugs': 'Loratadine, Fexofenadine',
            'emergency_level': 'low',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'pollen, dust, pet dander'
        },
        {
            'symptoms': 'skin rash, hives, itching',
            'condition': 'Skin Allergy',
            'severity': 'moderate',
            'duration': 'acute',
            'recommended_drug': 'Prednisone',
            'dosage': 'As prescribed',
            'usage': 'Take as directed by doctor',
            'caution': 'Steroid - requires medical supervision',
            'side_effects': 'Weight gain, mood changes, increased appetite',
            'drug_category': 'Corticosteroid',
            'alternative_drugs': 'Hydrocortisone cream, Antihistamines',
            'emergency_level': 'medium',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'food allergies, contact dermatitis'
        }
    ]
    
    # Infection conditions
    infection_data = [
        {
            'symptoms': 'sore throat, fever, swollen glands',
            'condition': 'Strep Throat',
            'severity': 'moderate',
            'duration': 'few_days',
            'recommended_drug': 'Amoxicillin',
            'dosage': '500mg capsules',
            'usage': 'Take 1 capsule three times daily',
            'caution': 'Complete full course of antibiotics',
            'side_effects': 'Diarrhea, nausea, allergic reactions',
            'drug_category': 'Penicillin',
            'alternative_drugs': 'Azithromycin, Cephalexin',
            'emergency_level': 'medium',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'bacterial infection, weakened immunity'
        },
        {
            'symptoms': 'chest infection, persistent cough, fever',
            'condition': 'Bronchitis',
            'severity': 'moderate',
            'duration': 'week_or_more',
            'recommended_drug': 'Azithromycin',
            'dosage': '250mg tablets',
            'usage': 'Take 2 tablets on day 1, then 1 tablet daily',
            'caution': 'Take on empty stomach',
            'side_effects': 'Stomach upset, diarrhea',
            'drug_category': 'Macrolide',
            'alternative_drugs': 'Amoxicillin, Doxycycline',
            'emergency_level': 'medium',
            'age_group': 'adult',
            'gender_specific': 'all',
            'lifestyle_factors': 'smoking, pollution, respiratory infection'
        }
    ]
    
    # Combine all data
    all_data = (headache_data + fever_data + cough_data + cold_data + 
                body_pain_data + stomach_data + allergy_data + infection_data)
    
    # Add to dictionary
    for item in all_data:
        for key, value in item.items():
            data[key].append(value)
    
    # Create DataFrame
    df = pd.DataFrame(data)
    
    # Save to Excel
    excel_filename = 'medical_ai_training_data.xlsx'
    df.to_excel(excel_filename, index=False, engine='openpyxl')
    
    print(f"✅ Medical AI training data saved to {excel_filename}")
    print(f"📊 Total records: {len(df)}")
    print(f"🏥 Conditions covered: {df['condition'].nunique()}")
    print(f"💊 Drugs included: {df['recommended_drug'].nunique()}")
    
    # Create summary statistics
    summary_data = {
        'Metric': [
            'Total Training Records',
            'Unique Conditions',
            'Unique Drugs',
            'Drug Categories',
            'Emergency Levels',
            'Age Groups',
            'Gender Specificity',
            'Lifestyle Factors'
        ],
        'Count': [
            len(df),
            df['condition'].nunique(),
            df['recommended_drug'].nunique(),
            df['drug_category'].nunique(),
            df['emergency_level'].nunique(),
            df['age_group'].nunique(),
            df['gender_specific'].nunique(),
            len(set([item for sublist in df['lifestyle_factors'].str.split(', ') for item in sublist for item in sublist]))
        ]
    }
    
    summary_df = pd.DataFrame(summary_data)
    summary_filename = 'medical_ai_training_summary.xlsx'
    summary_df.to_excel(summary_filename, index=False, engine='openpyxl')
    
    print(f"📈 Summary statistics saved to {summary_filename}")
    
    return excel_filename, summary_filename

def create_drug_interaction_data():
    """Create drug interaction dataset"""
    
    interaction_data = {
        'drug_1': [],
        'drug_2': [],
        'interaction_type': [],
        'severity': [],
        'recommendation': [],
        'monitoring_required': []
    }
    
    interactions = [
        {
            'drug_1': 'Paracetamol',
            'drug_2': 'Warfarin',
            'interaction_type': 'Pharmacodynamic',
            'severity': 'moderate',
            'recommendation': 'Monitor INR levels closely',
            'monitoring_required': 'Yes'
        },
        {
            'drug_1': 'Ibuprofen',
            'drug_2': 'Aspirin',
            'interaction_type': 'Pharmacodynamic',
            'severity': 'high',
            'recommendation': 'Avoid concurrent use',
            'monitoring_required': 'Yes'
        },
        {
            'drug_1': 'Loratadine',
            'drug_2': 'Ketoconazole',
            'interaction_type': 'Pharmacokinetic',
            'severity': 'moderate',
            'recommendation': 'Monitor for increased side effects',
            'monitoring_required': 'Yes'
        },
        {
            'drug_1': 'Amoxicillin',
            'drug_2': 'Oral contraceptives',
            'interaction_type': 'Pharmacokinetic',
            'severity': 'moderate',
            'recommendation': 'Use additional contraception',
            'monitoring_required': 'Yes'
        },
        {
            'drug_1': 'Prednisone',
            'drug_2': 'NSAIDs',
            'interaction_type': 'Pharmacodynamic',
            'severity': 'high',
            'recommendation': 'Avoid concurrent use if possible',
            'monitoring_required': 'Yes'
        }
    ]
    
    for item in interactions:
        for key, value in item.items():
            interaction_data[key].append(value)
    
    df = pd.DataFrame(interaction_data)
    filename = 'drug_interaction_data.xlsx'
    df.to_excel(filename, index=False, engine='openpyxl')
    
    print(f"✅ Drug interaction data saved to {filename}")
    print(f"🔄 Total interactions: {len(df)}")
    
    return filename

def create_symptom_mapping_data():
    """Create comprehensive symptom mapping dataset"""
    
    mapping_data = {
        'user_input': [],
        'normalized_symptom': [],
        'medical_term': [],
        'body_system': [],
        'urgency_level': [],
        'common_conditions': []
    }
    
    symptom_mappings = [
        {
            'user_input': 'head hurts',
            'normalized_symptom': 'headache',
            'medical_term': 'Cephalgia',
            'body_system': 'Nervous System',
            'urgency_level': 'low_to_moderate',
            'common_conditions': 'Tension headache, Migraine, Cluster headache'
        },
        {
            'user_input': 'feeling hot',
            'normalized_symptom': 'fever',
            'medical_term': 'Pyrexia',
            'body_system': 'Immune System',
            'urgency_level': 'moderate',
            'common_conditions': 'Viral infection, Bacterial infection, Inflammation'
        },
        {
            'user_input': 'chesty cough',
            'normalized_symptom': 'cough',
            'medical_term': 'Tussis',
            'body_system': 'Respiratory System',
            'urgency_level': 'low_to_moderate',
            'common_conditions': 'Common cold, Bronchitis, Pneumonia'
        },
        {
            'user_input': 'stuffy nose',
            'normalized_symptom': 'nasal congestion',
            'medical_term': 'Nasal obstruction',
            'body_system': 'Respiratory System',
            'urgency_level': 'low',
            'common_conditions': 'Common cold, Allergic rhinitis, Sinusitis'
        },
        {
            'user_input': 'body ache',
            'normalized_symptom': 'body pain',
            'medical_term': 'Myalgia',
            'body_system': 'Musculoskeletal System',
            'urgency_level': 'low_to_moderate',
            'common_conditions': 'Viral infection, Overexertion, Fibromyalgia'
        },
        {
            'user_input': 'tummy ache',
            'normalized_symptom': 'stomach pain',
            'medical_term': 'Gastralgia',
            'body_system': 'Digestive System',
            'urgency_level': 'moderate',
            'common_conditions': 'Gastritis, GERD, Peptic ulcer'
        },
        {
            'user_input': 'throat hurts',
            'normalized_symptom': 'sore throat',
            'medical_term': 'Pharyngitis',
            'body_system': 'Respiratory System',
            'urgency_level': 'moderate',
            'common_conditions': 'Strep throat, Tonsillitis, Viral pharyngitis'
        },
        {
            'user_input': 'itchy skin',
            'normalized_symptom': 'itching',
            'medical_term': 'Pruritus',
            'body_system': 'Integumentary System',
            'urgency_level': 'low_to_moderate',
            'common_conditions': 'Allergic reaction, Dermatitis, Eczema'
        }
    ]
    
    for item in symptom_mappings:
        for key, value in item.items():
            mapping_data[key].append(value)
    
    df = pd.DataFrame(mapping_data)
    filename = 'symptom_mapping_data.xlsx'
    df.to_excel(filename, index=False, engine='openpyxl')
    
    print(f"✅ Symptom mapping data saved to {filename}")
    print(f"🗺️ Total mappings: {len(df)}")
    
    return filename

def main():
    """Main function to generate all training data files"""
    
    print("🏥 GENERATING AI TRAINING DATA FILES")
    print("=" * 60)
    
    # Generate main training data
    main_file, summary_file = create_medical_training_data()
    
    # Generate drug interaction data
    interaction_file = create_drug_interaction_data()
    
    # Generate symptom mapping data
    mapping_file = create_symptom_mapping_data()
    
    print("\n📊 FILES GENERATED:")
    print(f"1. {main_file} - Main medical training data")
    print(f"2. {summary_file} - Training data summary")
    print(f"3. {interaction_file} - Drug interaction data")
    print(f"4. {mapping_file} - Symptom mapping data")
    
    print("\n🎯 HOW TO USE THIS DATA:")
    print("1. Use main training data to train the AI model")
    print("2. Use drug interaction data for safety checks")
    print("3. Use symptom mapping for natural language processing")
    print("4. Update the AI recommender with learned patterns")
    
    print("\n✅ AI TRAINING DATA READY!")
    print("=" * 60)

if __name__ == "__main__":
    main()
