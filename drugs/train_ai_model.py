#!/usr/bin/env python3
"""
AI Model Training Integration with Excel Data
"""

import pandas as pd
import json
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
import pickle
import os

class MedicalAITrainer:
    """AI Model Trainer for Medical Recommendations"""
    
    def __init__(self):
        self.training_data = None
        self.symptom_mapping = None
        self.drug_interactions = None
        self.vectorizer = TfidfVectorizer(max_features=1000, stop_words='english')
        self.model = MultinomialNB()
        self.trained = False
    
    def load_training_data(self, excel_file='medical_ai_training_data.xlsx'):
        """Load training data from Excel file"""
        try:
            self.training_data = pd.read_excel(excel_file)
            print(f"✅ Loaded {len(self.training_data)} training records")
            return True
        except Exception as e:
            print(f"❌ Error loading training data: {e}")
            return False
    
    def load_symptom_mapping(self, excel_file='symptom_mapping_data.xlsx'):
        """Load symptom mapping data from Excel file"""
        try:
            self.symptom_mapping = pd.read_excel(excel_file)
            print(f"✅ Loaded {len(self.symptom_mapping)} symptom mappings")
            return True
        except Exception as e:
            print(f"❌ Error loading symptom mapping: {e}")
            return False
    
    def load_drug_interactions(self, excel_file='drug_interaction_data.xlsx'):
        """Load drug interaction data from Excel file"""
        try:
            self.drug_interactions = pd.read_excel(excel_file)
            print(f"✅ Loaded {len(self.drug_interactions)} drug interactions")
            return True
        except Exception as e:
            print(f"❌ Error loading drug interactions: {e}")
            return False
    
    def preprocess_symptoms(self, symptoms_text):
        """Preprocess symptoms text using mapping data"""
        if self.symptom_mapping is None:
            return symptoms_text.lower()
        
        # Convert to lowercase
        symptoms_lower = symptoms_text.lower()
        
        # Apply symptom mapping
        for _, row in self.symptom_mapping.iterrows():
            user_input = row['user_input'].lower()
            if user_input in symptoms_lower:
                symptoms_lower = symptoms_lower.replace(user_input, row['normalized_symptom'])
        
        return symptoms_lower
    
    def train_condition_classifier(self):
        """Train AI model to classify conditions from symptoms"""
        if self.training_data is None:
            print("❌ No training data loaded")
            return False
        
        # Prepare features and labels
        X = self.training_data['symptoms'].astype(str)
        y = self.training_data['condition']
        
        # Split data
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        
        # Vectorize symptoms
        X_train_vec = self.vectorizer.fit_transform(X_train)
        X_test_vec = self.vectorizer.transform(X_test)
        
        # Train model
        self.model.fit(X_train_vec, y_train)
        
        # Evaluate
        y_pred = self.model.predict(X_test_vec)
        accuracy = accuracy_score(y_test, y_pred)
        
        print(f"🎯 Model trained with accuracy: {accuracy:.2f}")
        print("📊 Classification Report:")
        print(classification_report(y_test, y_pred))
        
        self.trained = True
        return True
    
    def predict_condition(self, symptoms_text, severity='moderate', duration='few_days'):
        """Predict condition and recommend treatment"""
        if not self.trained:
            print("❌ Model not trained yet")
            return None
        
        # Preprocess symptoms
        processed_symptoms = self.preprocess_symptoms(symptoms_text)
        
        # Vectorize and predict
        symptoms_vec = self.vectorizer.transform([processed_symptoms])
        predicted_condition = self.model.predict(symptoms_vec)[0]
        
        # Get confidence scores
        probabilities = self.model.predict_proba(symptoms_vec)[0]
        confidence = max(probabilities)
        
        # Find matching training data for recommendations
        matching_data = self.training_data[
            self.training_data['condition'] == predicted_condition
        ]
        
        if len(matching_data) == 0:
            return None
        
        # Get best match based on severity and duration
        best_match = self.find_best_match(matching_data, severity, duration)
        
        # Check for drug interactions
        interactions = self.check_drug_interactions(best_match['recommended_drug'])
        
        result = {
            'predicted_condition': predicted_condition,
            'confidence': confidence,
            'recommended_drug': best_match['recommended_drug'],
            'dosage': best_match['dosage'],
            'usage': best_match['usage'],
            'caution': best_match['caution'],
            'side_effects': best_match['side_effects'],
            'drug_category': best_match['drug_category'],
            'alternative_drugs': best_match['alternative_drugs'],
            'emergency_level': best_match['emergency_level'],
            'drug_interactions': interactions,
            'age_group': best_match['age_group'],
            'gender_specific': best_match['gender_specific'],
            'lifestyle_factors': best_match['lifestyle_factors']
        }
        
        return result
    
    def find_best_match(self, matching_data, severity, duration):
        """Find best matching recommendation based on severity and duration"""
        best_score = 0
        best_match = matching_data.iloc[0]
        
        for _, row in matching_data.iterrows():
            score = 0
            
            # Severity matching
            if row['severity'] == severity:
                score += 3
            elif (severity == 'mild' and row['severity'] in ['mild_to_moderate']) or \
                 (severity == 'moderate' and row['severity'] in ['mild_to_moderate', 'moderate']) or \
                 (severity == 'severe' and row['severity'] in ['moderate', 'severe']):
                score += 1
            
            # Duration matching
            if row['duration'] == duration:
                score += 2
            elif self.duration_matches(duration, row['duration']):
                score += 1
            
            if score > best_score:
                best_score = score
                best_match = row
        
        return best_match
    
    def duration_matches(self, input_duration, data_duration):
        """Check if duration categories match"""
        duration_groups = {
            'few_hours': ['few_hours', 'hours_to_days'],
            'few_days': ['few_days', 'few_hours_to_days'],
            'week_or_more': ['week_or_more', 'chronic'],
            'chronic': ['chronic', 'week_or_more']
        }
        
        return data_duration in duration_groups.get(input_duration, [])
    
    def check_drug_interactions(self, recommended_drug):
        """Check for drug interactions"""
        if self.drug_interactions is None:
            return []
        
        interactions = []
        for _, row in self.drug_interactions.iterrows():
            if row['drug_1'] == recommended_drug or row['drug_2'] == recommended_drug:
                interactions.append({
                    'interacting_drug': row['drug_2'] if row['drug_1'] == recommended_drug else row['drug_1'],
                    'interaction_type': row['interaction_type'],
                    'severity': row['severity'],
                    'recommendation': row['recommendation'],
                    'monitoring_required': row['monitoring_required']
                })
        
        return interactions
    
    def save_model(self, model_file='medical_ai_model.pkl', vectorizer_file='medical_vectorizer.pkl'):
        """Save trained model and vectorizer"""
        if not self.trained:
            print("❌ No trained model to save")
            return False
        
        try:
            # Save model
            with open(model_file, 'wb') as f:
                pickle.dump(self.model, f)
            
            # Save vectorizer
            with open(vectorizer_file, 'wb') as f:
                pickle.dump(self.vectorizer, f)
            
            print(f"✅ Model saved to {model_file}")
            print(f"✅ Vectorizer saved to {vectorizer_file}")
            return True
        except Exception as e:
            print(f"❌ Error saving model: {e}")
            return False
    
    def load_model(self, model_file='medical_ai_model.pkl', vectorizer_file='medical_vectorizer.pkl'):
        """Load pre-trained model and vectorizer"""
        try:
            # Load model
            with open(model_file, 'rb') as f:
                self.model = pickle.load(f)
            
            # Load vectorizer
            with open(vectorizer_file, 'rb') as f:
                self.vectorizer = pickle.load(f)
            
            self.trained = True
            print(f"✅ Model loaded from {model_file}")
            print(f"✅ Vectorizer loaded from {vectorizer_file}")
            return True
        except Exception as e:
            print(f"❌ Error loading model: {e}")
            return False
    
    def generate_training_report(self):
        """Generate comprehensive training report"""
        if self.training_data is None:
            print("❌ No training data available")
            return
        
        print("\n📊 TRAINING DATA ANALYSIS:")
        print(f"• Total Records: {len(self.training_data)}")
        print(f"• Unique Conditions: {self.training_data['condition'].nunique()}")
        print(f"• Unique Drugs: {self.training_data['recommended_drug'].nunique()}")
        print(f"• Drug Categories: {self.training_data['drug_category'].nunique()}")
        print(f"• Emergency Levels: {self.training_data['emergency_level'].nunique()}")
        
        print("\n🏥 CONDITION DISTRIBUTION:")
        condition_counts = self.training_data['condition'].value_counts()
        for condition, count in condition_counts.items():
            print(f"• {condition}: {count} records")
        
        print("\n💊 DRUG CATEGORY DISTRIBUTION:")
        drug_counts = self.training_data['drug_category'].value_counts()
        for category, count in drug_counts.items():
            print(f"• {category}: {count} records")
        
        print("\n🚨 EMERGENCY LEVEL DISTRIBUTION:")
        emergency_counts = self.training_data['emergency_level'].value_counts()
        for level, count in emergency_counts.items():
            print(f"• {level}: {count} records")

def main():
    """Main training function"""
    
    print("🤖 MEDICAL AI MODEL TRAINING")
    print("=" * 60)
    
    # Initialize trainer
    trainer = MedicalAITrainer()
    
    # Load all data files
    print("\n📂 LOADING TRAINING DATA:")
    trainer.load_training_data()
    trainer.load_symptom_mapping()
    trainer.load_drug_interactions()
    
    # Generate training report
    trainer.generate_training_report()
    
    # Train the model
    print("\n🎯 TRAINING AI MODEL:")
    if trainer.train_condition_classifier():
        print("✅ Model training completed successfully")
    
    # Save the model
    print("\n💾 SAVING MODEL:")
    trainer.save_model()
    
    # Test the model
    print("\n🧪 TESTING MODEL:")
    test_cases = [
        "I have headache and fever",
        "dry cough and sore throat",
        "runny nose and sneezing",
        "body pain and muscle aches",
        "stomach ache and acid reflux"
    ]
    
    for test_case in test_cases:
        result = trainer.predict_condition(test_case)
        if result:
            print(f"\n📝 Test: '{test_case}'")
            print(f"   Predicted: {result['predicted_condition']}")
            print(f"   Confidence: {result['confidence']:.2f}")
            print(f"   Recommended: {result['recommended_drug']}")
            print(f"   Emergency: {result['emergency_level']}")
    
    print("\n✅ AI MODEL TRAINING COMPLETE!")
    print("=" * 60)
    
    print("\n🎯 NEXT STEPS:")
    print("1. Use the trained model in the Flask application")
    print("2. Update the AI recommender route to use this model")
    print("3. Implement continuous learning from new cases")
    print("4. Regularly update training data with new medical information")

if __name__ == "__main__":
    main()
