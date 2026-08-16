"""
NLP-Powered Medical Assistant - Advanced Natural Language Processing
Trained to understand simple disease descriptions and provide accurate medications with dosages
"""

import re
import json
import nltk
from nltk.tokenize import word_tokenize, sent_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
from consultation_function import generate_professional_medical_consultation

# Download NLTK data (only needed once)
try:
    nltk.data.find('tokenizers/punkt')
    nltk.data.find('corpora/stopwords')
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('punkt')
    nltk.download('stopwords')
    nltk.download('wordnet')

class NLPMedicalAssistant:
    """Advanced NLP-powered medical assistant with disease recognition and medication recommendations"""
    
    def __init__(self):
        self.lemmatizer = WordNetLemmatizer()
        self.stop_words = set(stopwords.words('english'))
        self.disease_database = self._load_comprehensive_disease_database()
        self.medication_database = self._load_medication_database()
        self.symptom_mapping = self._load_symptom_mapping()
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self._build_knowledge_base()
        
    def _load_comprehensive_disease_database(self):
        """Comprehensive disease database with NLP-friendly descriptions"""
        return {
            # Diabetes variations
            'diabetes_type_1': {
                'keywords': ['diabetes', 'type 1', 't1dm', 'insulin dependent', 'juvenile', 'autoimmune', 'pancreasas', 'blood sugar', 'glucose'],
                'symptoms': ['frequent urination', 'excessive thirst', 'hunger', 'weight loss', 'fatigue', 'blurred vision'],
                'medications': [
                    {'name': 'Insulin Glargine (Lantus)', 'dosage': '10-20 units subcutaneously once daily at bedtime', 'type': 'basal_insulin'},
                    {'name': 'Insulin Lispro (Humalog)', 'dosage': '0.1-0.2 units/kg 15 minutes before meals', 'type': 'mealtime_insulin'},
                    {'name': 'Insulin Aspart (NovoLog)', 'dosage': '0.1-0.2 units/kg before meals', 'type': 'rapid_insulin'},
                    {'name': 'Metformin (adjunct)', 'dosage': '500mg twice daily with meals', 'type': 'insulin_sensitizer'}
                ]
            },
            'diabetes_type_2': {
                'keywords': ['diabetes', 'type 2', 't2dm', 'adult onset', 'insulin resistance', 'metabolic', 'blood sugar', 'glucose'],
                'symptoms': ['increased thirst', 'frequent urination', 'hunger', 'fatigue', 'blurred vision', 'slow healing', 'numbness'],
                'medications': [
                    {'name': 'Metformin (Glucophage)', 'dosage': '500mg twice daily with meals, titrate to 2000mg/day', 'type': 'first_line'},
                    {'name': 'Empagliflozin (Jardiance)', 'dosage': '10-25mg once daily in morning', 'type': 'sglt2_inhibitor'},
                    {'name': 'Semaglutide (Ozempic)', 'dosage': '0.25mg weekly, titrate to 1-2mg', 'type': 'glp1_agonist'},
                    {'name': 'Sitagliptin (Januvia)', 'dosage': '100mg once daily', 'type': 'dpp4_inhibitor'},
                    {'name': 'Lisinopril', 'dosage': '10-40mg daily for renal protection', 'type': 'ace_inhibitor'}
                ]
            },
            
            # Respiratory conditions
            'rhinitis': {
                'keywords': ['runny nose', 'stuffy nose', 'nasal congestion', 'sneezing', 'allergy', 'rhinitis', 'sinus', 'postnasal drip'],
                'symptoms': ['runny nose', 'nasal congestion', 'sneezing', 'itchy eyes', 'watery eyes', 'postnasal drip'],
                'medications': [
                    {'name': 'Azelastine (Astelin)', 'dosage': '1-2 sprays per nostril daily', 'type': 'antihistamine_spray'},
                    {'name': 'Fluticasone (Flonase)', 'dosage': '1-2 sprays per nostril once daily', 'type': 'corticosteroid_spray'},
                    {'name': 'Loratadine (Claritin)', 'dosage': '10mg once daily', 'type': 'oral_antihistamine'},
                    {'name': 'Pseudoephedrine (Sudafed)', 'dosage': '30-60mg every 4-6 hours PRN', 'type': 'decongestant'},
                    {'name': 'Ipratropium (Atrovent)', 'dosage': '2 sprays per nostril 2-3 times daily', 'type': 'anticholinergic'}
                ]
            },
            'asthma': {
                'keywords': ['asthma', 'wheezing', 'shortness of breath', 'chest tightness', 'inhaler', 'bronchodilator'],
                'symptoms': ['wheezing', 'shortness of breath', 'chest tightness', 'coughing', 'difficulty breathing'],
                'medications': [
                    {'name': 'Albuterol (Proventil)', 'dosage': '2 puffs every 4-6 hours PRN', 'type': 'rescue_inhaler'},
                    {'name': 'Fluticasone/Salmeterol (Advair)', 'dosage': '1 puff twice daily', 'type': 'combination_inhaler'},
                    {'name': 'Montelukast (Singulair)', 'dosage': '10mg once daily at bedtime', 'type': 'leukotriene_modifier'},
                    {'name': 'Prednisone', 'dosage': '40-60mg daily for 5-7 days (acute)', 'type': 'oral_steroid'}
                ]
            },
            
            # Pain conditions
            'migraine': {
                'keywords': ['migraine', 'headache', 'throbbing pain', 'one-sided headache', 'light sensitivity', 'sound sensitivity'],
                'symptoms': ['throbbing headache', 'one-sided pain', 'nausea', 'vomiting', 'light sensitivity', 'sound sensitivity'],
                'medications': [
                    {'name': 'Sumatriptan (Imitrex)', 'dosage': '50-100mg PO at onset, may repeat once after 2 hours', 'type': 'triptan'},
                    {'name': 'Rizatriptan (Maxalt)', 'dosage': '5-10mg PO at onset', 'type': 'triptan'},
                    {'name': 'Naproxen Sodium (Aleve)', 'dosage': '220-550mg every 12 hours PRN', 'type': 'nsaid'},
                    {'name': 'Propranolol', 'dosage': '40-80mg twice daily (prevention)', 'type': 'beta_blocker'}
                ]
            },
            
            # Cardiovascular
            'hypertension': {
                'keywords': ['high blood pressure', 'hypertension', 'bp', 'elevated pressure', 'cardiovascular'],
                'symptoms': ['headaches', 'dizziness', 'nosebleeds', 'shortness of breath', 'chest pain'],
                'medications': [
                    {'name': 'Lisinopril', 'dosage': '10-40mg once daily', 'type': 'ace_inhibitor'},
                    {'name': 'Amlodipine', 'dosage': '5-10mg once daily', 'type': 'calcium_channel_blocker'},
                    {'name': 'Hydrochlorothiazide', 'dosage': '12.5-25mg once daily', 'type': 'diuretic'},
                    {'name': 'Metoprolol', 'dosage': '25-200mg daily', 'type': 'beta_blocker'},
                    {'name': 'Losartan', 'dosage': '25-100mg once daily', 'type': 'arb'}
                ]
            },
            
            # Common infections
            'urinary_tract_infection': {
                'keywords': ['uti', 'urinary tract infection', 'bladder infection', 'burning urination', 'frequent urination'],
                'symptoms': ['burning urination', 'frequent urination', 'urgency', 'pelvic pain', 'cloudy urine'],
                'medications': [
                    {'name': 'Nitrofurantoin (Macrobid)', 'dosage': '100mg twice daily for 5 days', 'type': 'antibiotic'},
                    {'name': 'Trimethoprim-Sulfamethoxazole (Bactrim)', 'dosage': '160/800mg twice daily for 3 days', 'type': 'antibiotic'},
                    {'name': 'Ciprofloxacin', 'dosage': '250-500mg twice daily for 3 days', 'type': 'fluoroquinolone'},
                    {'name': 'Phenazopyridine (Pyridium)', 'dosage': '100-200mg three times daily PRN', 'type': 'analgesic'}
                ]
            },
            
            # Gastrointestinal
            'gastroesophageal_reflux': {
                'keywords': ['gerd', 'acid reflux', 'heartburn', 'acid indigestion', 'stomach acid', 'esophagus'],
                'symptoms': ['heartburn', 'acid reflux', 'chest pain', 'regurgitation', 'difficulty swallowing'],
                'medications': [
                    {'name': 'Omeprazole (Prilosec)', 'dosage': '20-40mg once daily before breakfast', 'type': 'ppi'},
                    {'name': 'Pantoprazole (Protonix)', 'dosage': '40mg once daily', 'type': 'ppi'},
                    {'name': 'Famotidine (Pepcid)', 'dosage': '20mg twice daily', 'type': 'h2_blocker'},
                    {'name': 'Antacids (Maalox)', 'dosage': '1-2 tablespoons PRN', 'type': 'antacid'}
                ]
            }
        }
    
    def _load_medication_database(self):
        """Comprehensive medication database with detailed information"""
        return {
            'pain_medications': {
                'acetaminophen': {
                    'brand_names': ['Tylenol', 'Paracetamol'],
                    'dosage': '500-1000mg every 6 hours PRN',
                    'max_daily': '4000mg/24h',
                    'contraindications': ['liver disease', 'alcohol abuse'],
                    'side_effects': ['liver toxicity at high doses', 'rare allergic reactions']
                },
                'ibuprofen': {
                    'brand_names': ['Advil', 'Motrin'],
                    'dosage': '400-600mg every 6-8 hours PRN',
                    'max_daily': '2400mg/24h',
                    'contraindications': ['stomach ulcers', 'kidney disease', 'asthma'],
                    'side_effects': ['stomach irritation', 'kidney concerns', 'increased bleeding risk']
                },
                'naproxen': {
                    'brand_names': ['Aleve', 'Naprosyn'],
                    'dosage': '220-550mg every 12 hours PRN',
                    'max_daily': '1100mg/24h',
                    'contraindications': ['stomach ulcers', 'kidney disease', 'heart disease'],
                    'side_effects': ['GI bleeding risk', 'cardiovascular risks', 'kidney concerns']
                }
            },
            'diabetes_medications': {
                'metformin': {
                    'brand_names': ['Glucophage', 'Fortamet'],
                    'dosage': '500mg twice daily with meals, titrate to 2000mg/day',
                    'max_daily': '2550mg/24h',
                    'contraindications': ['renal failure', 'liver disease', 'alcoholism'],
                    'side_effects': ['GI upset', 'B12 deficiency', 'lactic acidosis (rare)']
                },
                'insulin_glargine': {
                    'brand_names': ['Lantus', 'Basaglar'],
                    'dosage': '10-20 units subcutaneously once daily at bedtime',
                    'type': 'basal_insulin',
                    'side_effects': ['hypoglycemia', 'weight gain', 'injection site reactions']
                },
                'empagliflozin': {
                    'brand_names': ['Jardiance'],
                    'dosage': '10-25mg once daily in morning',
                    'contraindications': ['type 1 diabetes', 'severe renal impairment'],
                    'side_effects': ['UTI risk', 'genital infections', 'dehydration']
                }
            }
        }
    
    def _load_symptom_mapping(self):
        """Advanced symptom mapping for NLP processing"""
        return {
            'pain_symptoms': {
                'headache': ['headache', 'head pain', 'migraine', 'cephalgia', 'head hurts'],
                'chest_pain': ['chest pain', 'chest discomfort', 'angina', 'heart pain'],
                'abdominal_pain': ['stomach pain', 'abdominal pain', 'belly pain', 'tummy ache'],
                'joint_pain': ['joint pain', 'arthritis', 'stiff joints', 'joint stiffness'],
                'muscle_pain': ['muscle pain', 'myalgia', 'muscle ache', 'body ache']
            },
            'respiratory_symptoms': {
                'cough': ['cough', 'coughing', 'persistent cough', 'dry cough', 'wet cough'],
                'shortness_of_breath': ['shortness of breath', 'dyspnea', 'breathlessness', 'difficulty breathing'],
                'wheezing': ['wheezing', 'wheeze', 'chest wheeze', 'breathing sounds'],
                'congestion': ['congestion', 'stuffy nose', 'nasal congestion', 'chest congestion']
            },
            'gastrointestinal_symptoms': {
                'nausea': ['nausea', 'queasy', 'sick to stomach', 'feeling sick'],
                'vomiting': ['vomiting', 'vomiting', 'throwing up', 'emesis'],
                'diarrhea': ['diarrhea', 'loose stools', 'watery stools', 'frequent bowel movements'],
                'constipation': ['constipation', 'difficulty passing stool', 'hard stools', 'infrequent bowel movements']
            },
            'general_symptoms': {
                'fever': ['fever', 'temperature', 'febrile', 'high temperature', 'pyrexia'],
                'fatigue': ['fatigue', 'tired', 'exhausted', 'lack of energy', 'lethargy'],
                'dizziness': ['dizziness', 'lightheaded', 'vertigo', 'dizzy spells'],
                'weakness': ['weakness', 'weak', 'lack of strength', 'muscle weakness']
            }
        }
    
    def _build_knowledge_base(self):
        """Build vectorized knowledge base for similarity matching"""
        self.disease_texts = []
        self.disease_names = []
        
        for disease_name, disease_info in self.disease_database.items():
            # Combine keywords and symptoms for comprehensive text
            text = ' '.join(disease_info['keywords'] + disease_info['symptoms'])
            self.disease_texts.append(text)
            self.disease_names.append(disease_name)
        
        # Fit vectorizer on disease texts
        if self.disease_texts:
            self.disease_vectors = self.vectorizer.fit_transform(self.disease_texts)
    
    def preprocess_text(self, text):
        """Advanced text preprocessing for NLP"""
        # Convert to lowercase and tokenize
        tokens = word_tokenize(text.lower())
        
        # Remove punctuation and non-alphabetic characters
        tokens = [re.sub(r'[^a-zA-Z]', '', token) for token in tokens]
        
        # Remove empty tokens and stop words
        tokens = [token for token in tokens if token and token not in self.stop_words]
        
        # Lemmatization
        tokens = [self.lemmatizer.lemmatize(token) for token in tokens]
        
        return ' '.join(tokens)
    
    def extract_symptoms_from_text(self, text):
        """Extract symptoms using NLP techniques"""
        preprocessed_text = self.preprocess_text(text)
        extracted_symptoms = []
        
        for symptom_category, symptoms in self.symptom_mapping.items():
            for symptom_name, symptom_variations in symptoms.items():
                for variation in symptom_variations:
                    if variation in preprocessed_text:
                        extracted_symptoms.append(symptom_name)
                        break
        
        return list(set(extracted_symptoms))  # Remove duplicates
    
    def identify_disease_from_text(self, user_input):
        """Identify disease using NLP similarity matching"""
        preprocessed_input = self.preprocess_text(user_input)
        
        if not self.disease_texts:
            return None, 0.0
        
        # Vectorize user input
        input_vector = self.vectorizer.transform([preprocessed_input])
        
        # Calculate cosine similarity with all diseases
        similarities = cosine_similarity(input_vector, self.disease_vectors)
        
        # Get best match
        best_match_idx = np.argmax(similarities[0])
        best_match_score = similarities[0][best_match_idx]
        
        # Threshold for confidence
        if best_match_score > 0.1:  # Lower threshold for better detection
            disease_name = self.disease_names[best_match_idx]
            return disease_name, best_match_score
        
        return None, 0.0
    
    def generate_nlp_medical_response(self, user_input, user_role='patient'):
        """Generate comprehensive NLP-powered medical response"""
        
        # Extract symptoms using NLP
        extracted_symptoms = self.extract_symptoms_from_text(user_input)
        
        # Identify disease using similarity matching
        identified_disease, confidence_score = self.identify_disease_from_text(user_input)
        
        # Generate response based on NLP analysis
        if identified_disease and confidence_score > 0.1:
            return self._generate_disease_specific_response(
                identified_disease, 
                extracted_symptoms, 
                confidence_score, 
                user_role
            )
        elif extracted_symptoms:
            return self._generate_symptom_based_response(extracted_symptoms, user_role)
        else:
            # Fallback to general consultation
            return generate_professional_medical_consultation(user_input, user_role)
    
    def _generate_disease_specific_response(self, disease_name, symptoms, confidence, user_role):
        """Generate detailed response for identified disease"""
        disease_info = self.disease_database.get(disease_name, {})
        medications = disease_info.get('medications', [])
        
        response = f"""
        <div class="nlp-medical-response">
            <div style="background: linear-gradient(135deg, #667eea, #764ba2); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🧠 AI-Powered Diagnosis</h3>
                <p style="color: white; margin: 0;">Confidence: {confidence:.2%} | Detected: {disease_name.replace('_', ' ').title()}</p>
            </div>
            
            <div style="background: #ffffff; padding: 20px; border-radius: 12px; border: 2px solid #667eea; margin-top: 15px;">
                <h4 style="color: #667eea; margin-bottom: 15px;">🎯 NLP Analysis Results</h4>
                
                <div style="background: #f8f9fa; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                    <strong style="color: #000000;">📝 Your Input Analysis:</strong><br>
                    <span style="color: #000000;">Symptoms detected: {', '.join(symptoms) if symptoms else 'General symptoms'}</span>
                </div>
                
                <div style="background: #e8f5e8; padding: 15px; border-radius: 8px; margin-bottom: 20px;">
                    <strong style="color: #000000;">🔍 Identified Condition:</strong><br>
                    <span style="color: #000000; font-weight: 600;">{disease_name.replace('_', ' ').title()}</span>
                </div>
                
                <h5 style="color: #000000; margin-bottom: 15px;">💊 Recommended Medications:</h5>
        """
        
        # Add detailed medication information
        for i, med in enumerate(medications[:5], 1):  # Limit to top 5 medications
            response += f"""
                <div style="background: #f8f9fa; padding: 15px; border-radius: 8px; margin-bottom: 15px; border-left: 4px solid #667eea;">
                    <strong style="color: #000000;">{i}. {med['name']}</strong><br>
                    <strong style="color: #000000;">💉 Dosage:</strong> <span style="color: #000000;">{med['dosage']}</span><br>
                    <strong style="color: #000000;">📋 Type:</strong> <span style="color: #000000;">{med['type'].replace('_', ' ').title()}</span>
                </div>
            """
        
        response += f"""
                <div style="background: #fff3cd; padding: 15px; border-radius: 8px; margin-top: 20px; border-left: 4px solid #ffc107;">
                    <strong style="color: #000000;">⚠️ Important Medical Disclaimer:</strong><br>
                    <span style="color: #000000;">This AI-powered diagnosis has {confidence:.1%} confidence. Please consult with a healthcare professional for proper diagnosis and treatment. This information is for educational purposes only.</span>
                </div>
                
                <div style="background: #d1ecf1; padding: 15px; border-radius: 8px; margin-top: 15px; border-left: 4px solid #17a2b8;">
                    <strong style="color: #000000;">🤖 AI Analysis:</strong><br>
                    <span style="color: #000000;">Our NLP system analyzed your symptoms and matched them with our medical database. The confidence score indicates how well your description matches known disease patterns.</span>
                </div>
            </div>
        </div>
        """
        
        return response
    
    def _generate_symptom_based_response(self, symptoms, user_role):
        """Generate response based on extracted symptoms"""
        response = f"""
        <div class="symptom-based-response">
            <div style="background: linear-gradient(135deg, #f093fb, #f5576c); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🔍 Symptom Analysis</h3>
                <p style="color: white; margin: 0;">AI-detected symptoms: {', '.join(symptoms)}</p>
            </div>
            
            <div style="background: #ffffff; padding: 20px; border-radius: 12px; border: 2px solid #f093fb; margin-top: 15px;">
                <h4 style="color: #f093fb; margin-bottom: 15px;">📋 Symptom-Based Recommendations</h4>
        """
        
        # General recommendations based on symptom categories
        if 'headache' in symptoms or 'chest_pain' in symptoms:
            response += self._get_pain_recommendations()
        
        if 'cough' in symptoms or 'shortness_of_breath' in symptoms:
            response += self._get_respiratory_recommendations()
        
        if 'nausea' in symptoms or 'vomiting' in symptoms:
            response += self._get_gi_recommendations()
        
        if 'fever' in symptoms:
            response += self._get_fever_recommendations()
        
        response += """
                <div style="background: #fff3cd; padding: 15px; border-radius: 8px; margin-top: 20px;">
                    <strong style="color: #856404;">💡 Recommendation:</strong><br>
                    Based on your symptoms, please consult with a healthcare provider for proper diagnosis.
                </div>
            </div>
        </div>
        """
        
        return response
    
    def _get_pain_recommendations(self):
        """Get pain management recommendations"""
        return """
        <div style="background: #f8f9fa; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <strong style="color: #dc3545;">🎯 Pain Management Options:</strong><br>
            • Acetaminophen (Tylenol) 500-1000mg every 6 hours PRN<br>
            • Ibuprofen (Advil) 400-600mg every 6-8 hours PRN<br>
            • Rest and avoid aggravating activities<br>
            • Cold or warm compresses as appropriate
        </div>
        """
    
    def _get_respiratory_recommendations(self):
        """Get respiratory symptom recommendations"""
        return """
        <div style="background: #f8f9fa; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <strong style="color: #17a2b8;">🌬️ Respiratory Care:</strong><br>
            • Stay hydrated with warm fluids<br>
            • Use humidifier to moisten air<br>
            • Rest and avoid irritants (smoke, dust)<br>
            • Over-the-counter decongestants if needed
        </div>
        """
    
    def _get_gi_recommendations(self):
        """Get gastrointestinal recommendations"""
        return """
        <div style="background: #f8f9fa; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <strong style="color: #28a745;">🤢 Stomach Symptom Care:</strong><br>
            • Clear liquids for 24 hours if vomiting<br>
            • BRAT diet (Banana, Rice, Applesauce, Toast)<br>
            • Small, frequent meals<br>
            • Avoid spicy, fatty, or acidic foods
        </div>
        """
    
    def _get_fever_recommendations(self):
        """Get fever management recommendations"""
        return """
        <div style="background: #f8f9fa; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
            <strong style="color: #ffc107;">🌡️ Fever Management:</strong><br>
            • Acetaminophen (Tylenol) 500-1000mg every 6 hours<br>
            • Increase fluid intake<br>
            • Light clothing and cool environment<br>
            • Rest and monitor temperature regularly
        </div>
        """

# Global NLP assistant instance
nlp_assistant = NLPMedicalAssistant()

def generate_nlp_powered_response(user_query, user_role='patient'):
    """Main function to generate NLP-powered medical responses"""
    return nlp_assistant.generate_nlp_medical_response(user_query, user_role)
