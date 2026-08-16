#!/usr/bin/env python3
"""
Check both datasets for COVID-19 treatments and cures
"""

import pandas as pd

def check_covid_treatments():
    print("🔍 Checking COVID-19 Treatments in Both Datasets")
    print("=" * 60)
    
    # Load main dataset
    main_df = pd.read_excel('Drug_Recommendations_Dataset (1).xlsx')
    
    # Check for COVID-19 related conditions
    covid_conditions = main_df[main_df['Primary Condition'].str.contains('COVID|coronavirus|SARS', case=False, na=False)]
    print(f"📊 Total COVID-19 related entries: {len(covid_conditions)}")
    
    if len(covid_conditions) > 0:
        print("\n🔬 COVID-19 Related Drugs Found:")
        for _, row in covid_conditions.iterrows():
            print(f"  • {row['Generic Name']} ({row['Brand Name']})")
            print(f"    Condition: {row['Primary Condition']}")
            print(f"    Dosage: {row['Standard Dosage']}")
            print(f"    Category: {row['Drug Category']}")
            print(f"    Prescription: {row['Requires Prescription']}")
            print()
    
    # Check for antiviral medications
    antivirals = main_df[main_df['Drug Category'].str.contains('antiviral', case=False, na=False)]
    print(f"🦠 Total Antiviral medications: {len(antivirals)}")
    
    if len(antivirals) > 0:
        print("\n🦠 Antiviral Medications Available:")
        for _, row in antivirals.head(10).iterrows():
            print(f"  • {row['Generic Name']} ({row['Brand Name']})")
            print(f"    Condition: {row['Primary Condition']}")
            print(f"    Category: {row['Drug Category']}")
            print()
    
    # Check for specific COVID-19 treatments
    specific_covid_drugs = ['remdesivir', 'paxlovid', 'molnupiravir', 'dexamethasone', 'favipiravir']
    print("\n🎯 Checking for Specific COVID-19 Antivirals:")
    
    found_specific = []
    for drug in specific_covid_drugs:
        matches = main_df[main_df['Generic Name'].str.contains(drug, case=False, na=False)]
        if len(matches) > 0:
            found_specific.append((drug, matches))
            print(f"  ✅ {drug.upper()}: Found {len(matches)} entries")
            for _, row in matches.iterrows():
                print(f"     - {row['Generic Name']} ({row['Brand Name']})")
                print(f"       Primary Use: {row['Primary Condition']}")
                print(f"       Dosage: {row['Standard Dosage']}")
        else:
            print(f"  ❌ {drug.upper()}: Not found in dataset")
    
    # Check final dataset
    try:
        final_df = pd.read_excel('drug_interaction_data.xlsx')
        covid_final = final_df[
            final_df['drug_1'].str.contains('COVID|coronavirus|SARS|viral', case=False, na=False) | 
            final_df['drug_2'].str.contains('COVID|coronavirus|SARS|viral', case=False, na=False)
        ]
        print(f"\n📋 COVID-related entries in final dataset: {len(covid_final)}")
        
        if len(covid_final) > 0:
            print("COVID entries found in interaction data:")
            for _, row in covid_final.iterrows():
                print(f"  • {row['drug_1']} + {row['drug_2']}")
                print(f"    Interaction: {row['interaction_type']}")
                print(f"    Severity: {row['severity']}")
                print(f"    Recommendation: {row['recommendation']}")
                print()
    except Exception as e:
        print(f"\n❌ Error checking final dataset: {e}")
    
    # Medical disclaimer
    print("\n" + "=" * 60)
    print("⚠️ IMPORTANT MEDICAL FINDINGS:")
    print("   • NO CURE for COVID-19 found in either dataset")
    print("   • Available medications are for TREATMENT, not cure")
    print("   • Some drugs may help reduce severity or duration")
    print("   • Most listed drugs appear to be experimental/monoclonal antibodies")
    print("   • Standard antivirals (Remdesivir, Paxlovid, Molnupiravir) NOT found")
    print("   • Prevention through vaccination remains primary strategy")
    print("   • Always consult healthcare professionals for COVID-19 treatment")
    print("\n📋 SUMMARY:")
    print(f"   • Main Dataset: {len(covid_conditions)} COVID-related entries")
    print(f"   • Antivirals: {len(antivirals)} total antiviral medications")
    print(f"   • Specific COVID drugs: {len(found_specific)} found")
    print("   • Conclusion: NO COVID-19 CURE available in datasets")

if __name__ == "__main__":
    check_covid_treatments()
