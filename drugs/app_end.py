# API endpoint for diseases
@app.route('/api/diseases')
def api_diseases():
    """Get list of all diseases/conditions from final.csv dataset"""
    try:
        global final_df
        if final_df.empty:
            return jsonify({'success': False, 'message': 'No disease data available'})
        
        # Use the correct column name from final.csv
        condition_column = 'disease'
        
        if condition_column not in final_df.columns:
            return jsonify({
                'success': False,
                'message': f'Column {condition_column} not found in final.csv dataset'
            })
        
        # Get unique conditions and filter out empty/null values
        conditions = final_df[condition_column].dropna().unique().tolist()
        conditions = [cond for cond in conditions if cond and str(cond).strip() != '']
        conditions = sorted(list(set(conditions)))  # Remove duplicates and sort
        
        return jsonify({
            'success': True,
            'conditions': conditions,
            'count': len(conditions),
            'total_drugs': len(final_df)
        })
        
    except Exception as e:
        print(f"Error loading diseases: {e}")
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/drugs/<condition>')
def api_drugs_by_condition(condition):
    """Get drugs for a specific condition from final.csv dataset"""
    try:
        global final_df
        if final_df.empty:
            return jsonify({'success': False, 'message': 'No drug data available'})
        
        # Find drugs for the condition
        condition_drugs = final_df[final_df['disease'].str.contains(condition, case=False, na=False)]
        
        if condition_drugs.empty:
            return jsonify({
                'success': False,
                'message': f'No drugs found for condition: {condition}'
            })
        
        # Get unique drugs
        unique_drugs = condition_drugs['drug'].dropna().unique().tolist()
        unique_drugs = [drug for drug in unique_drugs if drug and str(drug).strip() != '']
        unique_drugs = sorted(list(set(unique_drugs)))
        
        return jsonify({
            'success': True,
            'condition': condition,
            'drugs': unique_drugs,
            'count': len(unique_drugs)
        })
        
    except Exception as e:
        print(f"Error loading drugs for condition {condition}: {e}")
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/all-drugs')
def api_all_drugs():
    """Get all drugs from main dataset"""
    try:
        global drug_df
        if drug_df.empty:
            return jsonify({'success': False, 'message': 'No drug data available'})
        
        drugs = []
        for _, drug_row in drug_df.iterrows():
            drug_info = {
                'brand_name': drug_row.get('Brand Name', ''),
                'generic_name': drug_row.get('Generic Name', ''),
                'primary_condition': drug_row.get('Primary Condition', ''),
                'dosage_form': drug_row.get('Dosage Form', ''),
                'standard_dosage': drug_row.get('Standard Dosage', ''),
                'frequency': drug_row.get('Frequency', ''),
                'requires_prescription': drug_row.get('Requires Prescription', 'Yes'),
                'side_effects': drug_row.get('Side Effects', ''),
                'interactions': drug_row.get('Interactions', ''),
                'contraindications': drug_row.get('Contraindications', '')
            }
            drugs.append(drug_info)
        
        return jsonify({
            'success': True,
            'drugs': drugs,
            'count': len(drugs)
        })
        
    except Exception as e:
        print(f"Error loading all drugs: {e}")
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/all-combined-drugs')
def api_all_combined_drugs():
    """Get all drugs from both datasets"""
    try:
        global drug_df, final_df
        
        all_drugs = []
        main_count = 0
        final_count = 0
        
        # Add drugs from main dataset
        if not drug_df.empty:
            for _, drug_row in drug_df.iterrows():
                drug_info = {
                    'brand_name': drug_row.get('Brand Name', ''),
                    'generic_name': drug_row.get('Generic Name', ''),
                    'primary_condition': drug_row.get('Primary Condition', ''),
                    'dosage_form': drug_row.get('Dosage Form', ''),
                    'standard_dosage': drug_row.get('Standard Dosage', ''),
                    'frequency': drug_row.get('Frequency', ''),
                    'requires_prescription': drug_row.get('Requires Prescription', 'Yes'),
                    'side_effects': drug_row.get('Side Effects', ''),
                    'interactions': drug_row.get('Interactions', ''),
                    'contraindications': drug_row.get('Contraindications', ''),
                    'source': 'main_dataset'
                }
                all_drugs.append(drug_info)
                main_count += 1
        
        # Add drugs from final dataset
        if not final_df.empty:
            for _, final_row in final_df.iterrows():
                drug_info = {
                    'brand_name': final_row.get('drug', ''),
                    'generic_name': final_row.get('drug', ''),
                    'primary_condition': final_row.get('disease', ''),
                    'dosage_form': 'Not specified',
                    'standard_dosage': 'As prescribed',
                    'frequency': 'As directed',
                    'requires_prescription': 'Varies',
                    'side_effects': 'Consult doctor',
                    'interactions': 'Consult doctor',
                    'contraindications': 'Consult doctor',
                    'source': 'final_csv'
                }
                all_drugs.append(drug_info)
                final_count += 1
        
        return jsonify({
            'success': True,
            'drugs': all_drugs,
            'count': len(all_drugs),
            'main_dataset_count': main_count,
            'final_csv_count': final_count
        })
        
    except Exception as e:
        print(f"Error loading combined drugs: {e}")
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/drug-interactions', methods=['POST'])
def api_drug_interactions():
    """Check for drug interactions"""
    try:
        data = request.get_json()
        drugs = data.get('drugs', [])
        
        if len(drugs) < 2:
            return jsonify({
                'success': False,
                'message': 'Please provide at least 2 drugs to check interactions'
            })
        
        # Simple interaction checking (in a real system, this would use a comprehensive database)
        interactions = []
        
        # Check for common interactions
        interaction_pairs = {
            ('warfarin', 'aspirin'): 'Increased risk of bleeding',
            ('lisinopril', 'potassium supplements'): 'Hyperkalemia risk',
            ('metformin', 'iodinated contrast'): 'Lactic acidosis risk',
            ('statins', 'grapefruit'): 'Increased statin levels',
            ('ssri', 'maoi'): 'Serotonin syndrome risk'
        }
        
        for i, drug1 in enumerate(drugs):
            for drug2 in drugs[i+1:]:
                drug1_lower = drug1.lower()
                drug2_lower = drug2.lower()
                
                for (med1, med2), interaction in interaction_pairs.items():
                    if (med1 in drug1_lower and med2 in drug2_lower) or \
                       (med1 in drug2_lower and med2 in drug1_lower):
                        interactions.append({
                            'drug1': drug1,
                            'drug2': drug2,
                            'interaction': interaction,
                            'severity': 'moderate'
                        })
        
        return jsonify({
            'success': True,
            'interactions': interactions,
            'checked_drugs': drugs,
            'message': f'Checked {len(drugs)} drugs for interactions'
        })
        
    except Exception as e:
        print(f"Error checking drug interactions: {e}")
        return jsonify({'success': False, 'message': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
