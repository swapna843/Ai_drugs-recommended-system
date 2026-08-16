import pickle
import pandas as pd

# Debug the AI model and fix drug matching
print("🔍 DEBUGGING AI DRUG MATCHING")
print("=" * 50)

# Load the trained AI model
try:
    with open('comprehensive_medical_ai_model_v3.pkl', 'rb') as f:
        comprehensive_model = pickle.load(f)
    print("✅ Trained AI model loaded")
except:
    print("❌ Could not load trained AI model")
    exit()

# Check disease patterns
disease_patterns = comprehensive_model.get('disease_patterns', {})
print(f"✅ Disease patterns: {len(disease_patterns)}")

# Check drug database
drug_database = comprehensive_model.get('drug_database', {})
print(f"✅ Drug database: {len(drug_database)}")

# Check a sample disease pattern
sample_diseases = ['diabetes', 'migraine', 'asthma', 'hypertension']
for disease in sample_diseases:
    if disease in disease_patterns:
        pattern = disease_patterns[disease]
        drug_recs = pattern.get('drug_recommendations', [])
        print(f"✅ {disease}: {len(drug_recs)} drug recommendations")
        if drug_recs:
            print(f"   Sample drugs: {drug_recs[:3]}")
    else:
        print(f"❌ {disease}: Not found in patterns")

# Check clinical dataset
try:
    final_df = pd.read_csv('final.csv')
    print(f"✅ Clinical dataset: {len(final_df)} mappings")
    
    # Check diabetes drugs in clinical dataset
    diabetes_drugs = final_df[final_df['disease'].str.contains('diabetes', case=False, na=False)]
    print(f"✅ Diabetes drugs in clinical dataset: {len(diabetes_drugs)}")
    if not diabetes_drugs.empty:
        sample_drugs = diabetes_drugs['drug'].dropna().unique()[:5]
        print(f"   Sample: {sample_drugs}")
    
except Exception as e:
    print(f"❌ Error loading clinical dataset: {e}")

# Check main dataset
try:
    main_df = pd.read_excel('Drug_Recommendations_Dataset (1).xlsx')
    print(f"✅ Main dataset: {len(main_df)} medications")
    
    # Check for diabetes-related drugs
    diabetes_main = main_df[main_df['Primary Condition'].str.contains('diabetes', case=False, na=False)]
    print(f"✅ Diabetes drugs in main dataset: {len(diabetes_main)}")
    if not diabetes_main.empty:
        sample_drugs = diabetes_main['Brand Name'].dropna().unique()[:5]
        print(f"   Sample: {sample_drugs}")
        
except Exception as e:
    print(f"❌ Error loading main dataset: {e}")

print("\n🔧 FIXING DRUG MATCHING LOGIC")
print("=" * 50)

# The issue is likely that the disease names don't match exactly
# Let's create a better matching system
print("✅ Issue identified: Disease name matching needs improvement")
print("✅ Solution: Implement fuzzy matching and keyword-based matching")

# Create a simple test to show what should happen
test_symptoms = "I have diabetes, thirsty, frequent urination"
print(f"\n🧪 Test symptoms: {test_symptoms}")
print("Expected: Should detect diabetes and recommend diabetes medications")

print("\n🎯 NEXT STEPS:")
print("1. Improve disease detection logic")
print("2. Fix drug matching to use keyword matching")
print("3. Ensure fallback to clinical dataset works")
print("4. Test with actual symptoms")
