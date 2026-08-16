"""
Intelligent Sarathi Chatbot - Advanced AI Medical Assistant
Real-time response system with comprehensive medical knowledge
Integrated with National List of Essential Medicines (NLEM) 2011
"""

import re
import json
import random
from datetime import datetime, timedelta
from consultation_function import generate_professional_medical_consultation
from nlp_medical_assistant import generate_nlp_powered_response
from ultra_smart_medical_assistant import generate_ultra_smart_response
from nlem_database import (
    search_medicine, get_essential_medicine_info, get_dosage_information,
    get_medicines_by_section, get_medicine_categories, get_all_medicine_names
)
from nlem_complete_database import (
    search_complete_medicine, get_comprehensive_medicine_info, 
    get_all_complete_medicine_names, COMMON_MEDICINE_INFO
)
from medical_conditions_database import (
    search_medical_condition, get_condition_by_letter, get_all_conditions,
    get_medications_for_condition, get_conditions_by_category, get_all_categories,
    format_condition_info, generate_comprehensive_response
)

class IntelligentSarathi:
    """Advanced AI-powered medical assistant with real-time capabilities"""
    
    def __init__(self):
        self.context_memory = {}
        self.user_sessions = {}
        self.medical_knowledge_base = self._load_medical_knowledge()
        self.response_patterns = self._load_response_patterns()
        
    def _load_medical_knowledge(self):
        """Comprehensive medical knowledge base with NLEM 2011 and A-Z conditions integration"""
        return {
            'emergency_keywords': [
                'chest pain', 'heart attack', 'stroke', 'difficulty breathing', 'severe bleeding',
                'unconscious', 'seizure', 'overdose', 'suicide', 'self harm', 'emergency'
            ],
            'nlem_medicines': get_all_complete_medicine_names(),
            'nlem_categories': get_medicine_categories(),
            'common_medicines': list(COMMON_MEDICINE_INFO.keys()),
            'medical_conditions': get_all_conditions(),
            'condition_categories': get_all_categories(),
            'medicine_keywords': [
                'medicine', 'drug', 'medication', 'tablet', 'capsule', 'injection', 'syrup',
                'dosage', 'side effects', 'contraindications', 'essential medicine', 'nlem',
                'paracetamol', 'ibuprofen', 'aspirin', 'metformin', 'insulin', 'antibiotic'
            ],
            'condition_keywords': [
                'disease', 'condition', 'disorder', 'syndrome', 'illness', 'sickness',
                'infection', 'inflammation', 'pain', 'symptom', 'treatment', 'therapy'
            ],
            'chronic_conditions': {
                'diabetes': {
                    'type1': ['type 1 diabetes', 't1dm', 'insulin dependent', 'juvenile diabetes'],
                    'type2': ['type 2 diabetes', 't2dm', 'adult onset', 'insulin resistance'],
                    'general': ['diabetes', 'high blood sugar', 'hyperglycemia', 'blood sugar', 'dm']
                },
                'respiratory': {
                    'asthma': ['asthma', 'wheezing', 'bronchospasm', 'inhaler', 'bronchodilator'],
                    'rhinitis': ['rhinitis', 'runny nose', 'stuffy nose', 'nasal congestion', 'allergy']
                },
                'neurological': {
                    'migraine': ['migraine', 'headache', 'cephalgia', 'vascular headache', 'cluster headache'],
                    'general': ['headache', 'pain', 'neuralgia', 'neuropathy']
                },
                'cardiovascular': [
                    'hypertension', 'high blood pressure', 'bp', 'blood pressure', 'htn',
                    'heart disease', 'stroke', 'angina', 'cardiac'
                ],
                'gastrointestinal': {
                    'gerd': ['gerd', 'acid reflux', 'heartburn', 'acid indigestion', 'esophageal reflux'],
                    'general': ['stomach pain', 'abdominal pain', 'nausea', 'vomiting', 'diarrhea']
                },
                'infections': {
                    'uti': ['uti', 'urinary tract infection', 'bladder infection', 'cystitis', 'urine infection'],
                    'general': ['infection', 'bacteria', 'virus', 'fever']
                },
                'mental_health': [
                    'depression', 'anxiety', 'stress', 'bipolar', 'schizophrenia', 'ptsd'
                ],
                'oncology': {
                    'cancer': ['cancer', 'malignancy', 'tumor', 'carcinoma', 'sarcoma', 'leukemia', 'lymphoma', 'melanoma'],
                    'breast_cancer': ['breast cancer', 'breast carcinoma', 'breast tumor'],
                    'lung_cancer': ['lung cancer', 'lung carcinoma', 'lung tumor']
                }
            },
            'medications': {
                'pain_relievers': ['acetaminophen', 'ibuprofen', 'aspirin', 'naproxen', 'paracetamol', 'diclofenac'],
                'diabetes': ['metformin', 'insulin', 'glipizide', 'januvia', 'trulicity', 'glibenclamide'],
                'cardiovascular': ['lisinopril', 'metoprolol', 'atorvastatin', 'aspirin', 'amlodipine'],
                'mental_health': ['sertraline', 'fluoxetine', 'alprazolam', 'zoloft', 'diazepam'],
                'antibiotics': ['amoxicillin', 'azithromycin', 'ciprofloxacin', 'metronidazole', 'doxycycline']
            },
            'symptoms': {
                'general': ['fever', 'headache', 'fatigue', 'weakness', 'weight loss'],
                'respiratory': ['cough', 'shortness of breath', 'wheezing', 'chest congestion'],
                'gastrointestinal': ['nausea', 'vomiting', 'diarrhea', 'abdominal pain'],
                'neurological': ['dizziness', 'confusion', 'memory loss', 'numbness']
            }
        }
    
    def _load_response_patterns(self):
        """Response patterns for different interaction types"""
        return {
            'greeting': [
                "Hello! I'm Sarathi, your intelligent medical assistant. How can I help you today?",
                "Hi there! I'm here to provide you with accurate medical information. What health concerns can I assist with?",
                "Welcome! I'm Sarathi, your AI health companion. What medical questions do you have?"
            ],
            'empathy': [
                "I understand you're concerned about this. Let me provide you with comprehensive information.",
                "That sounds worrying. I'm here to help you understand this better.",
                "I can see this is important to you. Let me give you detailed medical guidance."
            ],
            'clarification': [
                "Could you provide more details about your symptoms?",
                "To give you the most accurate information, could you describe this in more detail?",
                "I'd like to understand your situation better. Can you tell me more?"
            ]
        }
    
    def analyze_query_intent(self, query, user_id=None):
        """Advanced query analysis with context awareness and NLEM medicine detection"""
        query_lower = query.lower().strip()
        
        # Check for emergency conditions first
        if self._is_emergency(query_lower):
            return {
                'intent': 'emergency',
                'urgency': 'high',
                'category': 'emergency_medical',
                'confidence': 0.95
            }
        
        # Check for medical conditions (A-Z database)
        condition_analysis = self._analyze_condition_query(query_lower)
        if condition_analysis['confidence'] > 0.3:
            return condition_analysis
        
        # Check for NLEM medicine queries
        medicine_analysis = self._analyze_medicine_query(query_lower)
        if medicine_analysis['confidence'] > 0.3:
            return medicine_analysis
        
        # Analyze medical intent
        medical_analysis = self._analyze_medical_intent(query_lower)
        if medical_analysis['confidence'] > 0.1:  # Lower threshold for minimal input
            return medical_analysis
        
        # Check for general health queries
        if self._is_health_query(query_lower):
            return {
                'intent': 'health_information',
                'urgency': 'low',
                'category': 'general_health',
                'confidence': 0.8
            }
        
        # Default to general assistance
        return {
            'intent': 'general_assistance',
            'urgency': 'low',
            'category': 'general',
            'confidence': 0.5
        }
    
    def _is_emergency(self, query):
        """Detect emergency medical situations"""
        emergency_patterns = self.medical_knowledge_base['emergency_keywords']
        return any(pattern in query for pattern in emergency_patterns)
    
    def _analyze_condition_query(self, query):
        """Analyze queries related to A-Z medical conditions with enhanced matching"""
        condition_keywords = self.medical_knowledge_base['condition_keywords']
        condition_keyword_score = sum(1 for keyword in condition_keywords if keyword in query)
        
        # Enhanced condition detection with special keywords - prioritize specific conditions
        special_condition_keywords = [
            'ringworm', 'tinea', 'fungal', 'flu', 'influenza', 'hiv', 'aids', 'immunodeficiency'
        ]
        
        # Specific cancer types - highest priority
        cancer_types = [
            'lung cancer', 'breast cancer', 'skin cancer', 'prostate cancer', 
            'colon cancer', 'colorectal cancer', 'ovarian cancer', 'pancreatic cancer',
            'brain cancer', 'leukemia', 'lymphoma', 'melanoma', 'bladder cancer',
            'kidney cancer', 'renal cancer', 'stomach cancer', 'gastric cancer',
            'liver cancer', 'hepatic cancer', 'esophageal cancer', 'cervical cancer',
            'uterine cancer', 'endometrial cancer', 'thyroid cancer', 'head and neck cancer',
            'head neck cancer', 'sarcoma', 'bone cancer', 'multiple myeloma', 'myeloma',
            'testicular cancer'
        ]
        
        # Check for specific cancer types first - highest priority
        for cancer_type in cancer_types:
            if cancer_type in query.lower():
                found_condition = search_medical_condition(cancer_type)
                if found_condition:
                    return {
                        'intent': 'medical_condition',
                        'urgency': 'low',
                        'category': 'specific_condition',
                        'confidence': 0.95,  # High confidence for specific cancer types
                        'condition': found_condition,
                        'details': {'condition_name': found_condition['condition']}
                    }
        
        # Check for HIV/AIDS with high priority
        hiv_aids_terms = ['hiv', 'aids', 'human immunodeficiency virus', 'acquired immunodeficiency syndrome']
        for term in hiv_aids_terms:
            if term in query.lower():
                found_condition = search_medical_condition(term)
                if found_condition:
                    return {
                        'intent': 'medical_condition',
                        'urgency': 'low',
                        'category': 'specific_condition',
                        'confidence': 0.95,  # High confidence for HIV/AIDS
                        'condition': found_condition,
                        'details': {'condition_name': found_condition['condition']}
                    }
        
        # Check for other special conditions
        special_keyword_score = sum(1 for keyword in special_condition_keywords if keyword in query)
        total_condition_score = condition_keyword_score + special_keyword_score
        
        if total_condition_score > 0:
            # Search for specific medical conditions
            found_condition = search_medical_condition(query)
            
            if found_condition:
                return {
                    'intent': 'medical_condition',
                    'urgency': 'low',
                    'category': 'specific_condition',
                    'confidence': 0.9,
                    'condition': found_condition,
                    'details': {'condition_name': found_condition['condition']}
                }
            else:
                # Enhanced condition detection
                for condition_name in self.medical_knowledge_base['medical_conditions']:
                    if condition_name.lower() in query or any(word in query for word in condition_name.lower().split()):
                        found_condition = search_medical_condition(condition_name)
                        if found_condition:
                            return {
                                'intent': 'medical_condition',
                                'urgency': 'low',
                                'category': 'specific_condition',
                                'confidence': 0.8,
                                'condition': found_condition,
                                'details': {'condition_name': found_condition['condition']}
                            }
                
                # Check special condition keywords
                for keyword in special_condition_keywords:
                    if keyword in query:
                        found_condition = search_medical_condition(keyword)
                        if found_condition:
                            return {
                                'intent': 'medical_condition',
                                'urgency': 'low',
                                'category': 'specific_condition',
                                'confidence': 0.7,
                                'condition': found_condition,
                                'details': {'condition_name': found_condition['condition']}
                            }
                
                return {
                    'intent': 'condition_general',
                    'urgency': 'low',
                    'category': 'general_condition',
                    'confidence': 0.6,
                    'details': {'keyword_matches': total_condition_score}
                }
        
        return {'confidence': 0.0}
    
    def _analyze_medicine_query(self, query):
        """Analyze queries related to NLEM medicines with comprehensive database"""
        scores = {}
        
        # Check for medicine-related keywords
        medicine_keywords = self.medical_knowledge_base['medicine_keywords']
        medicine_keyword_score = sum(1 for keyword in medicine_keywords if keyword in query)
        
        if medicine_keyword_score > 0:
            # Search for specific NLEM medicines in complete database
            found_medicines = []
            found_common_medicines = []
            
            # Check common medicines first (more detailed info available)
            for medicine_name in self.medical_knowledge_base['common_medicines']:
                if medicine_name.lower() in query or any(word in query for word in medicine_name.lower().split()):
                    found_common_medicines.append(medicine_name)
            
            # Then check complete NLEM database
            for medicine_name in self.medical_knowledge_base['nlem_medicines']:
                if medicine_name.lower() in query or any(word in query for word in medicine_name.lower().split()):
                    if medicine_name not in found_common_medicines:  # Avoid duplicates
                        found_medicines.append(medicine_name)
            
            # Prioritize common medicines
            all_found_medicines = found_common_medicines + found_medicines
            
            if all_found_medicines:
                return {
                    'intent': 'medicine_information',
                    'urgency': 'low',
                    'category': 'nlem_medicine',
                    'confidence': 0.9,
                    'medicines': all_found_medicines,
                    'common_medicines': found_common_medicines,
                    'details': {
                        'medicine_count': len(all_found_medicines),
                        'common_count': len(found_common_medicines),
                        'nlem_count': len(found_medicines)
                    }
                }
            else:
                return {
                    'intent': 'medicine_general',
                    'urgency': 'low',
                    'category': 'general_medicine',
                    'confidence': 0.6,
                    'details': {'keyword_matches': medicine_keyword_score}
                }
        
        return {'confidence': 0.0}
    
    def _analyze_medical_intent(self, query):
        """Comprehensive medical intent analysis"""
        scores = {}
        
        # Check for specific conditions
        for category, conditions in self.medical_knowledge_base['chronic_conditions'].items():
            if isinstance(conditions, dict):
                # Handle nested conditions like diabetes
                for subcategory, keywords in conditions.items():
                    score = self._calculate_keyword_match(query, keywords)
                    if score > 0:
                        scores[f"{category}_{subcategory}"] = score
            else:
                # Handle flat condition lists
                score = self._calculate_keyword_match(query, conditions)
                if score > 0:
                    scores[category] = score
        
        # Check for medication queries
        for category, meds in self.medical_knowledge_base['medications'].items():
            score = self._calculate_keyword_match(query, meds)
            if score > 0:
                scores[f"medication_{category}"] = score
        
        # Check for symptom queries
        for category, symptoms in self.medical_knowledge_base['symptoms'].items():
            score = self._calculate_keyword_match(query, symptoms)
            if score > 0:
                scores[f"symptom_{category}"] = score
        
        if scores:
            best_match = max(scores.items(), key=lambda x: x[1])
            return {
                'intent': 'medical_consultation',
                'urgency': 'medium',
                'category': best_match[0],
                'confidence': best_match[1],
                'details': self._extract_medical_details(query, best_match[0])
            }
        
        return {'confidence': 0.0}
    
    def _calculate_keyword_match(self, query, keywords):
        """Calculate confidence score for keyword matching"""
        matches = sum(1 for keyword in keywords if keyword in query)
        return matches / len(keywords) if keywords else 0
    
    def _extract_medical_details(self, query, category):
        """Extract specific medical details from query"""
        details = {
            'symptoms': [],
            'medications': [],
            'duration': None,
            'severity': None
        }
        
        # Extract duration patterns
        duration_patterns = [
            r'(\d+)\s*days?', r'(\d+)\s*weeks?', r'(\d+)\s*months?',
            r'(\d+)\s*years?', r'since\s+(\w+)', r'for\s+(\d+)\s*\w+'
        ]
        
        for pattern in duration_patterns:
            match = re.search(pattern, query)
            if match:
                details['duration'] = match.group(0)
                break
        
        # Extract severity indicators
        severity_words = ['mild', 'moderate', 'severe', 'extreme', 'worsening', 'improving']
        for word in severity_words:
            if word in query:
                details['severity'] = word
                break
        
        return details
    
    def _is_health_query(self, query):
        """Check if query is health-related"""
        health_keywords = [
            'health', 'healthy', 'wellness', 'fitness', 'exercise', 'diet',
            'nutrition', 'weight', 'sleep', 'stress', 'mental health',
            'prevention', 'checkup', 'screening', 'vitamin', 'supplement'
        ]
        return any(keyword in query for keyword in health_keywords)
    
    def generate_intelligent_response(self, query, user_id=None, user_role='general'):
        """Generate intelligent, context-aware response with NLEM medicine and A-Z conditions support"""
        try:
            # Analyze user intent
            intent_analysis = self.analyze_query_intent(query, user_id)
            
            # Store context for follow-up questions
            if user_id:
                self._store_context(user_id, query, intent_analysis)
            
            # Generate response based on intent
            if intent_analysis['intent'] == 'emergency':
                return self._generate_emergency_response(query, intent_analysis)
            
            elif intent_analysis['intent'] == 'medical_condition':
                return self._generate_condition_response(query, intent_analysis)
            
            elif intent_analysis['intent'] == 'condition_general':
                return self._generate_general_condition_response(query, intent_analysis)
            
            elif intent_analysis['intent'] == 'medicine_information':
                return self._generate_medicine_response(query, intent_analysis)
            
            elif intent_analysis['intent'] == 'medicine_general':
                return self._generate_general_medicine_response(query, intent_analysis)
            
            elif intent_analysis['intent'] == 'medical_consultation':
                return self._generate_medical_response(query, intent_analysis, user_role)
            
            elif intent_analysis['intent'] == 'health_information':
                return self._generate_health_response(query, intent_analysis)
            
            else:
                return self._generate_general_response(query, intent_analysis)
                
        except Exception as e:
            print(f"Error in intelligent response generation: {e}")
            return self._generate_fallback_response()
    
    def _store_context(self, user_id, query, intent_analysis):
        """Store conversation context for better follow-up responses"""
        if user_id not in self.context_memory:
            self.context_memory[user_id] = []
        
        self.context_memory[user_id].append({
            'timestamp': datetime.now(),
            'query': query,
            'intent': intent_analysis
        })
        
        # Keep only last 5 interactions for context
        if len(self.context_memory[user_id]) > 5:
            self.context_memory[user_id] = self.context_memory[user_id][-5:]
    
    def _generate_emergency_response(self, query, intent_analysis):
        """Generate emergency response with immediate action steps"""
        return f"""
        <div class="emergency-response" style="background: linear-gradient(135deg, #dc2626, #991b1b); padding: 20px; border-radius: 12px; color: white;">
            <div style="text-align: center; margin-bottom: 20px;">
                <h3 style="color: white; margin-bottom: 10px;">🚨 EMERGENCY MEDICAL SITUATION DETECTED</h3>
                <p style="color: white; font-size: 1.1rem; margin: 0;">Immediate Action Required</p>
            </div>
        </div>
        
        <div style="background: #fff3cd; border: 2px solid #ffc107; padding: 20px; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #856404; margin-bottom: 15px;">📞 IMMEDIATE ACTIONS:</h4>
            <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                <strong style="color: #dc3545;">1. Call Emergency Services Immediately:</strong><br>
                • 🇺🇸 United States: 911<br>
                • 🇬🇧 United Kingdom: 999<br>
                • 🇮🇳 India: 112 or 108<br>
                • 🇦🇺 Australia: 000<br>
                • Other countries: Dial local emergency number
            </div>
            
            <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                <strong style="color: #dc3545;">2. While Waiting for Help:</strong><br>
                • Stay calm and keep the person comfortable<br>
                • Loosen tight clothing if breathing difficulty<br>
                • Keep the person warm if cold/clammy<br>
                • Do not give food or drink if unconscious<br>
                • Monitor breathing and consciousness
            </div>
            
            <div style="background: white; padding: 15px; border-radius: 8px;">
                <strong style="color: #dc3545;">3. Critical Information for Emergency Services:</strong><br>
                • Exact location and landmarks<br>
                • Person's age and gender<br>
                • Current symptoms and when they started<br>
                • Known medical conditions or allergies<br>
                • Medications currently being taken
            </div>
        </div>
        
        <div style="background: #f8d7da; border: 2px solid #dc3545; padding: 15px; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #721c24; margin-bottom: 10px;">⚠️ WARNING:</h4>
            <p style="color: #721c24; margin: 0;">
                <strong>Do not wait!</strong> Emergency situations require immediate medical attention. 
                Every minute counts in life-threatening conditions. This AI cannot replace emergency medical care.
            </p>
        </div>
        """
    
    def _generate_medical_response(self, query, intent_analysis, user_role):
        """Generate comprehensive medical response with ultra-smart enhancement"""
        
        # First try ultra-smart system for minimal input processing
        try:
            ultra_smart_response = generate_ultra_smart_response(query, user_role)
            if ultra_smart_response and len(ultra_smart_response) > 100:
                return ultra_smart_response
        except Exception as e:
            print(f"Ultra-smart analysis failed, falling back to NLP: {e}")
        
        # Second try NLP-powered analysis for better understanding
        try:
            nlp_response = generate_nlp_powered_response(query, user_role)
            if nlp_response and len(nlp_response) > 100:
                return nlp_response
        except Exception as e:
            print(f"NLP analysis failed, falling back to standard consultation: {e}")
        
        # Final fallback to professional consultation
        base_response = generate_professional_medical_consultation(query, user_role)
        
        # Add context-aware enhancements
        if intent_analysis.get('details'):
            details = intent_analysis['details']
            enhancement = self._generate_context_enhancement(details)
            base_response = base_response.replace('</div></div>', f'{enhancement}</div></div>')
        
        return base_response
    
    def _generate_context_enhancement(self, details):
        """Generate context-aware enhancements to medical responses"""
        enhancement = ""
        
        if details.get('duration'):
            enhancement += f"""
            <div style="background: #e7f3ff; padding: 15px; border-radius: 8px; margin-top: 15px; border-left: 4px solid #0066cc;">
                <strong style="color: #0066cc;">⏰ Duration Analysis:</strong><br>
                Based on the duration mentioned ({details['duration']}), this condition requires careful monitoring.
                Consider seeking medical attention if symptoms persist beyond the expected recovery time.
            </div>
            """
        
        if details.get('severity'):
            severity_color = {
                'mild': '#28a745',
                'moderate': '#ffc107',
                'severe': '#dc3545',
                'extreme': '#6f42c1'
            }.get(details['severity'], '#6c757d')
            
            enhancement += f"""
            <div style="background: rgba({int(severity_color[1:3], 16)}, {int(severity_color[3:5], 16)}, {int(severity_color[5:7], 16)}, 0.1); 
                        padding: 15px; border-radius: 8px; margin-top: 15px; border-left: 4px solid {severity_color};">
                <strong style="color: {severity_color};">📊 Severity Assessment:</strong><br>
                {details['severity'].title()} severity detected. 
                {self._get_severity_advice(details['severity'])}
            </div>
            """
        
        return enhancement
    
    def _get_severity_advice(self, severity):
        """Get advice based on severity level"""
        advice_map = {
            'mild': "Home care and monitoring may be appropriate. Continue to observe symptoms.",
            'moderate': "Medical consultation recommended within 24-48 hours.",
            'severe': "Seek immediate medical attention. Do not delay.",
            'extreme': "Emergency medical care required immediately."
        }
        return advice_map.get(severity, "Monitor closely and seek medical advice if worsens.")
    
    def _generate_health_response(self, query, intent_analysis):
        """Generate health and wellness response"""
        return f"""
        <div class="health-response" style="background: linear-gradient(135deg, #28a745, #20c997); padding: 20px; border-radius: 12px; color: white;">
            <h3 style="color: white; margin-bottom: 15px;">🌿 Health & Wellness Guidance</h3>
            <p style="color: white; margin: 0;">Personalized health information for your wellness journey</p>
        </div>
        
        <div style="background: #f8f9fa; padding: 20px; border-radius: 12px; border-left: 4px solid #28a745; margin-top: 15px;">
            <h4 style="color: #28a745; margin-bottom: 15px;">💚 Comprehensive Health Recommendations</h4>
            
            <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                <strong style="color: #000000;">🥗 Nutrition & Diet:</strong><br>
                • <span style="color: #000000;">Balanced meals with lean proteins, whole grains, and vegetables</span><br>
                • <span style="color: #000000;">Limit processed foods, sugar, and saturated fats</span><br>
                • <span style="color: #000000;">Stay hydrated with 8-10 glasses of water daily</span><br>
                • <span style="color: #000000;">Consider portion control and mindful eating</span>
            </div>
            
            <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                <strong style="color: #000000;">🏃‍♂️ Physical Activity:</strong><br>
                • <span style="color: #000000;">150 minutes of moderate exercise weekly (30 min, 5 days)</span><br>
                • <span style="color: #000000;">Include both cardio and strength training</span><br>
                • <span style="color: #000000;">Start slow and gradually increase intensity</span><br>
                • <span style="color: #000000;">Choose activities you enjoy for consistency</span>
            </div>
            
            <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                <strong style="color: #000000;">😴 Sleep & Recovery:</strong><br>
                • <span style="color: #000000;">Aim for 7-9 hours of quality sleep per night</span><br>
                • <span style="color: #000000;">Maintain consistent sleep schedule</span><br>
                • <span style="color: #000000;">Create a relaxing bedtime routine</span><br>
                • <span style="color: #000000;">Limit screens 1 hour before bedtime</span>
            </div>
            
            <div style="background: white; padding: 15px; border-radius: 8px;">
                <strong style="color: #000000;">🧘 Mental Wellness:</strong><br>
                • <span style="color: #000000;">Practice stress management techniques (meditation, deep breathing)</span><br>
                • <span style="color: #000000;">Maintain social connections and support systems</span><br>
                • <span style="color: #000000;">Take regular breaks and practice self-care</span><br>
                • <span style="color: #000000;">Seek professional help if feeling overwhelmed</span>
            </div>
        </div>
        
        <div style="background: #d1ecf1; padding: 15px; border-radius: 8px; margin-top: 15px; border-left: 4px solid #17a2b8;">
            <strong style="color: #0c5460;">💡 Pro Tip:</strong><br>
            Small, consistent changes lead to significant health improvements over time. 
            Start with one area and gradually build healthy habits for sustainable wellness.
        </div>
        """
    
    def _generate_general_response(self, query, intent_analysis):
        """Generate general assistance response"""
        greeting_detected = any(word in query.lower() for word in ['hello', 'hi', 'hey', 'greetings'])
        
        if greeting_detected:
            return f"""
            <div class="greeting-response" style="background: linear-gradient(135deg, #667eea, #764ba2); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">👋 Hello! I'm Sarathi</h3>
                <p style="color: white; margin: 0;">Your intelligent medical assistant, ready to help with health concerns</p>
            </div>
            
            <div style="background: #f8f9fa; padding: 20px; border-radius: 12px; margin-top: 15px;">
                <h4 style="color: #667eea; margin-bottom: 15px;">🤖 How I Can Help You:</h4>
                
                <div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 15px;">
                    <div style="background: white; padding: 15px; border-radius: 8px; border-left: 4px solid #667eea;">
                        <strong style="color: #000000;">🩺 Medical Consultation</strong><br>
                        <small style="color: #000000;">Symptoms, diseases, medications, treatments</small>
                    </div>
                    
                    <div style="background: white; padding: 15px; border-radius: 8px; border-left: 4px solid #28a745;">
                        <strong style="color: #000000;">🌿 Health & Wellness</strong><br>
                        <small style="color: #000000;">Nutrition, exercise, lifestyle, prevention</small>
                    </div>
                    
                    <div style="background: white; padding: 15px; border-radius: 8px; border-left: 4px solid #ffc107;">
                        <strong style="color: #000000;">💊 Drug Information</strong><br>
                        <small style="color: #000000;">Medications, dosages, side effects, interactions</small>
                    </div>
                    
                    <div style="background: white; padding: 15px; border-radius: 8px; border-left: 4px solid #dc3545;">
                        <strong style="color: #000000;">🚨 Emergency Guidance</strong><br>
                        <small style="color: #000000;">Urgent symptoms, when to seek immediate care</small>
                    </div>
                </div>
                
                <div style="background: #e7f3ff; padding: 15px; border-radius: 8px; margin-top: 15px;">
                    <strong style="color: #000000;">💬 Ask me about:</strong><br>
                    <span style="color: #000000;">• Specific symptoms you're experiencing<br>
                    • Medical conditions and treatments<br>
                    • Medication information and side effects<br>
                    • Health and wellness advice<br>
                    • When to seek medical care</span>
                </div>
            </div>
            """
        else:
            return f"""
            <div class="general-response" style="background: linear-gradient(135deg, #6c757d, #495057); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🤖 General Assistance</h3>
                <p style="color: white; margin: 0;">I'm here to help with your health-related questions</p>
            </div>
            
            <div style="background: #f8f9fa; padding: 20px; border-radius: 12px; margin-top: 15px;">
                <h4 style="color: #000000; margin-bottom: 15px;">💡 How to Get Better Responses:</h4>
                
                <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                    <strong style="color: #000000;">📝 Be Specific:</strong><br>
                    <span style="color: #000000;">Instead of "I feel sick", try "I have headache, fever, and cough for 3 days"</span>
                </div>
                
                <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                    <strong style="color: #000000;">⏰ Include Duration:</strong><br>
                    <span style="color: #000000;">Mention how long you've had symptoms or when they started</span>
                </div>
                
                <div style="background: white; padding: 15px; border-radius: 8px;">
                    <strong style="color: #000000;">🎯 Mention Severity:</strong><br>
                    <span style="color: #000000;">Describe if symptoms are mild, moderate, or severe</span>
                </div>
                
                <div style="background: #e7f3ff; padding: 15px; border-radius: 8px; margin-top: 15px;">
                    <strong style="color: #000000;">🩺 Try asking about:</strong><br>
                    <span style="color: #000000;">• "What should I do for a severe headache?"<br>
                    • "Diabetes management and medication options"<br>
                    • "Runny nose and congestion treatment"<br>
                    • "When should I go to the emergency room?"</span>
                </div>
            </div>
            """
    
    def _generate_fallback_response(self):
        """Generate fallback response for errors"""
        return """
        <div class="fallback-response" style="background: linear-gradient(135deg, #3498db, #2980b9); padding: 20px; border-radius: 12px; color: white;">
            <h3 style="color: white; margin-bottom: 15px;">🤖 Sarathi Assistant</h3>
            <p style="color: white; margin: 0;">I'm experiencing technical difficulties, but I'm still here to help</p>
        </div>
        
        <div style="background: #f8f9fa; padding: 20px; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #3498db; margin-bottom: 15px;">🔄 Basic Medical Assistance:</h4>
            
            <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                <strong style="color: #3498db;">🩺 Common Conditions I Can Help With:</strong><br>
                • Fever, headache, pain management<br>
                • Diabetes (Type 1 & Type 2)<br>
                • Respiratory conditions (cough, cold, asthma)<br>
                • Essential medicines and drug information<br>
                • General health and wellness
            </div>
            
            <div style="background: #fff3cd; padding: 15px; border-radius: 8px; margin-top: 15px;">
                <strong style="color: #856404;">⚠️ Important:</strong><br>
                For accurate medical advice, please rephrase your question or try again in a moment.
                If this is an emergency, please call your local emergency services immediately.
            </div>
        </div>
        """
    
    def _generate_medicine_response(self, query, intent_analysis):
        """Generate response for specific NLEM medicine queries with comprehensive information"""
        medicines = intent_analysis.get('medicines', [])
        common_medicines = intent_analysis.get('common_medicines', [])
        response_parts = []
        
        # Header
        response_parts.append("""
        <div class="medicine-response" style="background: linear-gradient(135deg, #2ecc71, #27ae60); padding: 20px; border-radius: 12px; color: white;">
            <h3 style="color: white; margin-bottom: 15px;">💊 National List of Essential Medicines (NLEM) 2011</h3>
            <p style="color: white; margin: 0;">Providing comprehensive information about India's essential medicines database</p>
        </div>
        """)
        
        # Display common medicines with detailed information first
        if common_medicines:
            response_parts.append(f"""
            <div style="background: #e8f5e8; padding: 20px; border-radius: 12px; margin-top: 15px;">
                <h4 style="color: #2ecc71; margin-bottom: 15px;">🌟 Common Essential Medicines</h4>
            """)
            
            for medicine_name in common_medicines[:3]:  # Limit to first 3 common medicines
                medicine_info = get_comprehensive_medicine_info(medicine_name)
                if medicine_info:
                    response_parts.append(f"""
                    <div style="background: white; padding: 20px; border-radius: 8px; margin-bottom: 15px;">
                        <h5 style="color: #27ae60; margin-bottom: 15px;">📋 {medicine_name.title()}</h5>
                        <div style="color: #000000; line-height: 1.6;">
                            {medicine_info}
                        </div>
                    </div>
                    """)
            
            response_parts.append("</div>")
        
        # Display other NLEM medicines
        other_medicines = [med for med in medicines if med not in common_medicines]
        if other_medicines:
            response_parts.append(f"""
            <div style="background: #f8f9fa; padding: 20px; border-radius: 12px; margin-top: 15px;">
                <h4 style="color: #2ecc71; margin-bottom: 15px;">📚 Other Essential Medicines</h4>
            """)
            
            for medicine_name in other_medicines[:3]:  # Limit to first 3 other medicines
                medicine_info = get_comprehensive_medicine_info(medicine_name)
                if medicine_info:
                    response_parts.append(f"""
                    <div style="background: white; padding: 15px; border-radius: 8px; margin-bottom: 15px;">
                        <h5 style="color: #27ae60; margin-bottom: 10px;">📋 {medicine_name.title()}</h5>
                        <div style="color: #000000;">
                            {medicine_info}
                        </div>
                    </div>
                    """)
            
            response_parts.append("</div>")
        
        # Additional NLEM information
        response_parts.append("""
        <div style="background: #e7f3ff; padding: 20px; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #3498db; margin-bottom: 15px;">ℹ️ About NLEM 2011</h4>
            <ul style="color: #000000; margin: 0; padding-left: 20px;">
                <li>Contains 348 essential medicines across 27 therapeutic categories</li>
                <li>Published by Ministry of Health & Family Welfare, Government of India</li>
                <li>Guides procurement and supply of medicines in public sector</li>
                <li>Ensures availability of quality medicines at affordable prices</li>
                <li>Updated periodically based on disease burden and treatment advances</li>
            </ul>
        </div>
        
        <div style="background: #fff3cd; padding: 15px; border-radius: 8px; margin-top: 15px;">
            <strong style="color: #856404;">⚠️ Medical Disclaimer:</strong><br>
            <span style="color: #000000;">This information is for educational purposes only. Always consult a qualified healthcare professional before taking any medication. The information provided does not replace professional medical advice.</span>
        </div>
        
        <div style="background: #d4edda; padding: 15px; border-radius: 8px; margin-top: 15px;">
            <strong style="color: #155724;">💡 Tips for Safe Medicine Use:</strong><br>
            <span style="color: #000000;">• Always read the label and follow instructions<br>
            • Check expiration dates before use<br>
            • Store medicines as directed (cool, dry place)<br>
            • Keep out of reach of children<br>
            • Never share prescription medications<br>
            • Report side effects to your doctor</span>
        </div>
        """)
        
        return ''.join(response_parts)
    
    def _generate_general_medicine_response(self, query, intent_analysis):
        """Generate response for general medicine queries"""
        response_parts = []
        
        # Header
        response_parts.append("""
        <div class="general-medicine-response" style="background: linear-gradient(135deg, #9b59b6, #8e44ad); padding: 20px; border-radius: 12px; color: white;">
            <h3 style="color: white; margin-bottom: 15px;">💊 Essential Medicines Information</h3>
            <p style="color: white; margin: 0;">I can help you with information about essential medicines and drugs</p>
        </div>
        """)
        
        # Popular medicines
        popular_medicines = ["Paracetamol", "Ibuprofen", "Aspirin", "Metformin", "Insulin", "Diclofenac"]
        response_parts.append("""
        <div style="background: #f8f9fa; padding: 20px; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #9b59b6; margin-bottom: 15px;">🌟 Popular Essential Medicines</h4>
            <div style="background: white; padding: 15px; border-radius: 8px;">
        """)
        
        for medicine in popular_medicines:
            response_parts.append(f"""
            <div style="margin-bottom: 10px;">
                <strong style="color: #000000;">• {medicine}:</strong>
                <span style="color: #666;">Ask me about "{medicine.lower()}" for detailed information</span>
            </div>
            """)
        
        response_parts.append("""
            </div>
        </div>
        
        <div style="background: #e7f3ff; padding: 20pxpx; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #3498db; margin-bottom: 15px;">🔍 How to Ask About Medicines:</h4>
            <div style="background: white; padding: 15px; border-radius: 8px;">
                <ul style="color: #000000; margin: 0; padding-left: 20px;">
                    <li>"Tell me about paracetamol"</li>
                    <li>"What is the dosage for ibuprofen?"</li>
                    <li>"Information about metformin"</li>
                    <li>"Essential medicines for diabetes"</li>
                    <li>"NLEM list for pain relief"</li>
                </ul>
            </div>
        </div>
        """)
        
        return ''.join(response_parts)
    
    def _generate_condition_response(self, query, intent_analysis):
        """Generate response for specific medical condition queries"""
        condition = intent_analysis.get('condition')
        response_parts = []
        
        # Header
        response_parts.append("""
        <div class="condition-response" style="background: linear-gradient(135deg, #e74c3c, #c0392b); padding: 20px; border-radius: 12px; color: white;">
            <h3 style="color: white; margin-bottom: 15px;">🏥 Medical Condition Information</h3>
            <p style="color: white; margin: 0;">Comprehensive information about medical conditions and treatments</p>
        </div>
        """)
        
        # Condition information
        if condition:
            condition_info = format_condition_info(condition)
            if condition_info:
                response_parts.append(f"""
                <div style="background: #f8f9fa; padding: 20px; border-radius: 12px; margin-top: 15px;">
                    <h4 style="color: #e74c3c; margin-bottom: 15px;">📋 {condition['condition']}</h4>
                    <div style="background: white; padding: 20px; border-radius: 8px; color: #000000; line-height: 1.6;">
                        {condition_info}
                    </div>
                </div>
                """)
        
        # Additional medical information
        response_parts.append("""
        <div style="background: #fff3cd; padding: 15px; border-radius: 8px; margin-top: 15px;">
            <strong style="color: #856404;">⚠️ Medical Disclaimer:</strong><br>
            <span style="color: #000000;">This information is for educational purposes only. Always consult a qualified healthcare professional for proper diagnosis and treatment.</span>
        </div>
        
        <div style="background: #d1ecf1; padding: 15px; border-radius: 8px; margin-top: 15px;">
            <strong style="color: #0c5460;">💡 Additional Resources:</strong><br>
            <span style="color: #000000;">• Ask about medications for this condition<br>
            • Request information about side effects<br>
            • Learn about preventive measures<br>
            • Understand treatment options</span>
        </div>
        """)
        
        return ''.join(response_parts)
    
    def _generate_general_condition_response(self, query, intent_analysis):
        """Generate response for general medical condition queries with expanded database"""
        response_parts = []
        
        # Header
        response_parts.append("""
        <div class="general-condition-response" style="background: linear-gradient(135deg, #f39c12, #e67e22); padding: 20px; border-radius: 12px; color: white;">
            <h3 style="color: white; margin-bottom: 15px;">🏥 Comprehensive Medical Conditions Database</h3>
            <p style="color: white; margin: 0;">I can help you with information about 40+ medical conditions including cancers and infectious diseases</p>
        </div>
        """)
        
        # A-Z conditions overview
        response_parts.append("""
        <div style="background: #f8f9fa; padding: 20px; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #f39c12; margin-bottom: 15px;">📚 Medical Conditions Available (A-Z + More)</h4>
            <div style="background: white; padding: 15px; border-radius: 8px;">
        """)
        
        # Sample conditions from different categories
        sample_conditions = [
            ("A", "Atopic Dermatitis (Eczema)", "Dermatology"),
            ("B", "Bipolar Disorder", "Psychiatry"),
            ("C", "Cystic Fibrosis", "Pulmonology"),
            ("D", "Type 1 Diabetes", "Endocrinology"),
            ("E", "Endometriosis", "Gynecology"),
            ("M", "Multiple Sclerosis", "Neurology"),
            ("S", "Sickle Cell Disease", "Hematology"),
            ("RINGWORM", "Ringworm (Tinea)", "Dermatology"),
            ("INFLUENZA", "Influenza (Flu)", "Infectious Disease"),
            ("HIV", "HIV", "Infectious Disease"),
            ("BREAST_CANCER", "Breast Cancer", "Oncology"),
            ("LUNG_CANCER", "Lung Cancer", "Oncology"),
            ("LEUKEMIA", "Leukemia", "Hematology/Oncology"),
            ("MELANOMA", "Melanoma", "Dermatology/Oncology"),
            ("THYROID_CANCER", "Thyroid Cancer", "Endocrinology/Oncology")
        ]
        
        for letter, condition, category in sample_conditions:
            response_parts.append(f"""
            <div style="margin-bottom: 10px;">
                <strong style="color: #000000;">• {letter} - {condition}:</strong>
                <span style="color: #666;">{category}</span>
            </div>
            """)
        
        response_parts.append("""
            </div>
        </div>
        
        <div style="background: #e8f5e8; padding: 20px; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #27ae60; margin-bottom: 15px;">🦠 Infectious Diseases</h4>
            <div style="background: white; padding: 15px; border-radius: 8px;">
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Ringworm:</strong> Fungal infection with antifungal treatments</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Influenza:</strong> Viral respiratory infection with antivirals</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• HIV:</strong> Human Immunodeficiency Virus with antiretroviral therapy</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• AIDS:</strong> Advanced HIV with comprehensive treatment</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Lyme Disease:</strong> Tick-borne bacterial infection</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Pertussis:</strong> Whooping cough with antibiotic treatment</div>
            </div>
        </div>
        
        <div style="background: #fff3cd; padding: 20px; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #856404; margin-bottom: 15px;">🔬 HIV/AIDS Treatments Available</h4>
            <div style="background: white; padding: 15px; border-radius: 8px;">
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• HIV Medications:</strong> Tenofovir, Emtricitabine, Dolutegravir, Efavirenz</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• AIDS Treatment:</strong> Antiretroviral therapy (ART) combinations</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Pediatric HIV:</strong> Child-friendly formulations and dosing</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Prevention:</strong> PrEP and PEP medications available</div>
            </div>
        </div>
        
        <div style="background: #ffe8e8; padding: 20px; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #e74c3c; margin-bottom: 15px;">🎗️ Comprehensive Cancer Database (25+ Types)</h4>
            <div style="background: white; padding: 15px; border-radius: 8px;">
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Common Cancers:</strong> Breast, Lung, Prostate, Colorectal, Skin</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Blood Cancers:</strong> Leukemia, Lymphoma, Multiple Myeloma</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Gynecologic:</strong> Ovarian, Cervical, Uterine Cancer</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Gastrointestinal:</strong> Stomach, Liver, Pancreatic, Esophageal</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Urologic:</strong> Bladder, Kidney, Testicular Cancer</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Specialized:</strong> Brain, Thyroid, Head & Neck, Sarcoma, Melanoma</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Modern Treatments:</strong> Targeted therapy, Immunotherapy, Precision medicine</div>
            </div>
        </div>
        
        <div style="background: #f0f8ff; padding: 20px; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #4682b4; margin-bottom: 15px;">💊 Advanced Cancer Medications Available</h4>
            <div style="background: white; padding: 15px; border-radius: 8px;">
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Targeted Therapies:</strong> EGFR, ALK, BRAF, HER2 inhibitors</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Immunotherapies:</strong> PD-1/PD-L1 inhibitors, CAR-T therapy</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Hormone Therapies:</strong> Anti-androgens, Aromatase inhibitors</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Traditional Chemo:</strong> Platinum agents, Taxanes, Anthracyclines</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Supportive Care:</strong> Anti-emetics, Growth factors, Bone modifiers</div>
                <div style="margin-bottom: 8px;"><strong style="color: #000000;">• Pediatric Options:</strong> Child-friendly dosing and formulations</div>
            </div>
        </div>
        
        <div style="background: #e7f3ff; padding: 20px; border-radius: 12px; margin-top: 15px;">
            <h4 style="color: #3498db; margin-bottom: 15px;">🔍 How to Ask About Cancer Conditions:</h4>
            <div style="background: white; padding: 15px; border-radius: 8px;">
                <ul style="color: #000000; margin: 0; padding-left: 20px;">
                    <li>"Tell me about lung cancer"</li>
                    <li>"Breast cancer treatments"</li>
                    <li>"Medications for leukemia"</li>
                    <li>"Stomach cancer therapy options"</li>
                    <li>"Kidney cancer targeted therapy"</li>
                    <li>"Melanoma immunotherapy"</li>
                    <li>"Thyroid cancer radioactive iodine"</li>
                    <li>"Multiple myeloma new drugs"</li>
                    <li>"Pediatric leukemia treatment"</li>
                    <li>"Head and neck cancer surgery"</li>
                </ul>
            </div>
        </div>
        
        <div style="background: #d4edda; padding: 15px; border-radius: 8px; margin-top: 15px;">
            <strong style="color: #155724;">📊 Comprehensive Cancer Coverage:</strong><br>
            <span style="color: #000000;">• 25+ Cancer Types with detailed information<br>
            • 200+ Cancer-specific medications<br>
            • Targeted therapy and immunotherapy options<br>
            • Pediatric oncology considerations<br>
            • Stage-specific treatment approaches<br>
            • Molecular marker-based therapies<br>
            • Supportive care medications<br>
            • HIV/AIDS with antiretroviral therapy (ART)<br>
            • 42+ other medical conditions from A to Z</span>
        </div>
        """)
        
        return ''.join(response_parts)

# Global instance for the application
intelligent_sarathi = IntelligentSarathi()

def generate_intelligent_sarathi_response(query, user_id=None, user_role='general'):
    """Main function to generate intelligent Sarathi responses"""
    return intelligent_sarathi.generate_intelligent_response(query, user_id, user_role)
