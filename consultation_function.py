def generate_professional_medical_consultation(query, role):
    """Professional medical consultation with medication recommendations"""
    
    query_lower = query.lower()
    
    # Enhanced Disease Detection for Runny Nose and Diabetes
    if any(symptom in query_lower for symptom in ['runny nose', 'rhinitis', 'nasal congestion', 'stuffy nose', 'sneezing']):
        return """
        <div class="enhanced-medical-response">
            <div style="background: linear-gradient(135deg, #00b4d8, #0077b6); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🩺 Professional Medical Consultation: Rhinitis (Runny Nose)</h3>
            </div>
            <div style="background: #ffffff; padding: 20px; border-radius: 8px; border: 2px solid #00b4d8; margin-top: 10px;">
                <strong style="color: #000000; font-size: 16px;">🎯 Diagnosis:</strong> Allergic/Viral Rhinitis<br><br>
                
                <strong style="color: #000000; font-size: 16px;">💊 Prescription Medications:</strong><br>
                <div style="margin-left: 20px; margin-bottom: 15px; background: #f8f9fa; padding: 15px; border-radius: 6px;">
                    <strong style="color: #000000;">1. Azelastine (Astelin)</strong> - Antihistamine Nasal Spray<br>
                    <strong style="color: #d63384;">Dosage:</strong> 1-2 sprays per nostril daily<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Localized effect, minimal systemic side effects, rapid onset<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Bitter taste, nasal irritation, drowsiness<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 2 sprays per nostril<br><br>
                    
                    <strong style="color: #000000;">2. Fluticasone Propionate (Flonase)</strong> - Corticosteroid Nasal Spray<br>
                    <strong style="color: #d63384;">Dosage:</strong> 1-2 sprays per nostril once daily<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Anti-inflammatory, treats both allergies and non-allergic rhinitis<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Takes 3-7 days for full effect, nasal dryness<br>
                    <strong style="color: #ffc107;">⚠️ Duration:</strong> Long-term use requires monitoring<br><br>
                    
                    <strong style="color: #000000;">3. Loratadine (Claritin)</strong> - Oral Antihistamine<br>
                    <strong style="color: #d63384;">Dosage:</strong> 10mg once daily<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Non-drowsy, once daily, well-tolerated<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Less effective for severe congestion, headache<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 10mg/24h<br><br>
                    
                    <strong style="color: #000000;">4. Pseudoephedrine (Sudafed)</strong> - Decongestant<br>
                    <strong style="color: #d63384;">Dosage:</strong> 30-60mg every 4-6 hours PRN<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Powerful decongestant, reduces nasal swelling<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Increases BP, insomnia, requires pharmacy purchase<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 240mg/24h<br><br>
                    
                    <strong style="color: #000000;">5. Ipratropium (Atrovent)</strong> - Anticholinergic Nasal Spray<br>
                    <strong style="color: #d63384;">Dosage:</strong> 2 sprays per nostril 2-3 times daily<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Reduces runny nose specifically, non-drowsy<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Nasal dryness, bitter taste, headache<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 6 sprays per nostril
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #ffc107;">
                    <strong style="color: #856404;">🚨 Red Flags - Seek ER if:</strong><br>
                    • High fever >102°F with nasal symptoms<br>
                    • Severe facial pain or swelling<br>
                    • Vision changes or eye pain<br>
                    • Stiff neck with headache<br>
                    • Symptoms persist >10 days
                </div>
                
                <div style="background: #d1ecf1; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #17a2b8;">
                    <strong style="color: #0c5460;">💡 Professional Tips:</strong><br>
                    • Use saline nasal spray for moisture<br>
                    • Identify and avoid allergens (pollen, dust, pets)<br>
                    • Use air purifier and humidifier<br>
                    • Avoid nasal decongestant sprays >3 days (rebound effect)
                </div>
            </div>
        </div>
        """
    
    elif any(symptom in query_lower for symptom in ['diabetes', 'high blood sugar', 'hyperglycemia']):
        return """
        <div class="enhanced-medical-response">
            <div style="background: linear-gradient(135deg, #dc2626, #991b1b); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🩺 Professional Medical Consultation: Diabetes Management</h3>
            </div>
            <div style="background: #ffffff; padding: 20px; border-radius: 8px; border: 2px solid #dc2626; margin-top: 10px;">
                <strong style="color: #000000; font-size: 16px;">🎯 Diagnosis:</strong> Diabetes Mellitus<br><br>
                
                <strong style="color: #000000; font-size: 16px;">💊 Prescription Medications:</strong><br>
                <div style="margin-left: 20px; margin-bottom: 15px; background: #f8f9fa; padding: 15px; border-radius: 6px;">
                    <strong style="color: #000000;">1. Metformin (Glucophage)</strong> - First-line for Type 2<br>
                    <strong style="color: #d63384;">Dosage:</strong> 500mg twice daily with meals, titrate to 2000mg/day<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Weight neutral, cardiovascular benefits, inexpensive<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> GI upset, B12 deficiency, lactic acidosis risk (rare)<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 2550mg/24h<br><br>
                    
                    <strong style="color: #000000;">2. Insulin Glargine (Lantus)</strong> - Basal Insulin<br>
                    <strong style="color: #d63384;">Dosage:</strong> 10-20 units subcutaneously once daily at bedtime<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> 24-hour coverage, predictable, low hypoglycemia risk<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Injection site reactions, weight gain, cost<br>
                    <strong style="color: #ffc107;">⚠️ Monitoring:</strong> Check fasting glucose daily<br><br>
                    
                    <strong style="color: #000000;">3. Empagliflozin (Jardiance)</strong> - SGLT2 Inhibitor<br>
                    <strong style="color: #d63384;">Dosage:</strong> 10-25mg once daily in morning<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Cardiovascular and renal protection, weight loss<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> UTI risk, genital infections, dehydration<br>
                    <strong style="color: #ffc107;">⚠️ Contraindications:</strong> Type 1 diabetes, severe renal impairment<br><br>
                    
                    <strong style="color: #000000;">4. Sitagliptin (Januvia)</strong> - DPP-4 Inhibitor<br>
                    <strong style="color: #d63384;">Dosage:</strong> 100mg once daily<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Weight neutral, minimal hypoglycemia, well-tolerated<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Expensive, pancreatitis risk, limited efficacy<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 100mg/24h<br><br>
                    
                    <strong style="color: #000000;">5. Lispro (Humalog)</strong> - Mealtime Insulin<br>
                    <strong style="color: #d63384;">Dosage:</strong> 0.1-0.2 units/kg 15 minutes before meals<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Rapid onset, mimics natural insulin response<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Hypoglycemia risk, weight gain, injections<br>
                    <strong style="color: #ffc107;">⚠️ Timing:</strong> Must be taken with meals
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #ffc107;">
                    <strong style="color: #856404;">🚨 Emergency - Seek ER if:</strong><br>
                    • Blood glucose >250mg/dL with ketones<br>
                    • Blood glucose <70mg/dL with confusion<br>
                    • Nausea, vomiting, abdominal pain with high glucose<br>
                    • Fruity breath odor or rapid breathing (DKA)<br>
                    • Loss of consciousness or seizures
                </div>
                
                <div style="background: #d1ecf1; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #17a2b8;">
                    <strong style="color: #0c5460;">💡 Diabetes Management:</strong><br>
                    • Monitor blood glucose 2-4 times daily<br>
                    • Follow consistent carbohydrate meal plan<br>
                    • Exercise 150 minutes weekly (moderate intensity)<br>
                    • Check feet daily for sores or infections<br>
                    • Annual eye, kidney, and nerve exams<br>
                    • Maintain A1C <7% for most patients
                </div>
            </div>
        </div>
        """
    
    elif any(symptom in query_lower for symptom in ['type 1 diabetes', 't1dm', 'insulin dependent', 'juvenile diabetes']):
        return """
        <div class="enhanced-medical-response">
            <div style="background: linear-gradient(135deg, #dc2626, #991b1b); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🩺 Professional Medical Consultation: Type 1 Diabetes</h3>
            </div>
            <div style="background: #ffffff; padding: 20px; border-radius: 8px; border: 2px solid #dc2626; margin-top: 10px;">
                <strong style="color: #000000; font-size: 16px;">🎯 Diagnosis:</strong> Type 1 Diabetes Mellitus (Autoimmune)<br><br>
                
                <strong style="color: #000000; font-size: 16px;">💊 Essential Insulin Therapy:</strong><br>
                <div style="margin-left: 20px; margin-bottom: 15px; background: #f8f9fa; padding: 15px; border-radius: 6px;">
                    <strong style="color: #000000;">1. Multiple Daily Injections (MDI)</strong><br>
                    <strong style="color: #d63384;">Basal Insulin:</strong> Glargine 10-20 units daily or Detemir 10-20 units BID<br>
                    <strong style="color: #d63384;">Bolus Insulin:</strong> Lispro/Aspart 0.1-0.2 units/kg before meals<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Flexible, mimics natural pancreas, proven efficacy<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Multiple injections, hypoglycemia risk, burden<br><br>
                    
                    <strong style="color: #000000;">2. Insulin Pump Therapy</strong><br>
                    <strong style="color: #d63384;">Basal Rate:</strong> 0.5-1.5 units/hour (individualized)<br>
                    <strong style="color: #d63384;">Bolus:</strong> 1 unit per 10-15g carbohydrates + correction factor<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Better glucose control, fewer injections, lifestyle flexibility<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Cost, device issues, infection risk<br><br>
                    
                    <strong style="color: #000000;">3. CGM Integration</strong><br>
                    <strong style="color: #d63384;">Devices:</strong> Dexcom G6, Libre 3, Medtronic sensors<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Real-time glucose, trend arrows, hypoglycemia prevention<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Cost, sensor irritation, calibration needs
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #ffc107;">
                    <strong style="color: #856404;">🚨 DKA Emergency - Seek ER if:</strong><br>
                    • Blood glucose >250mg/dL with moderate/large ketones<br>
                    • Nausea, vomiting, abdominal pain<br>
                    • Fruity breath, rapid breathing (Kussmaul)<br>
                    • Dehydration, confusion, drowsiness<br>
                    • Blood pH <7.3 or bicarbonate <15 mEq/L
                </div>
                
                <div style="background: #d1ecf1; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #17a2b8;">
                    <strong style="color: #0c5460;">💡 Type 1 Management:</strong><br>
                    • Check glucose 6-10 times daily or use CGM<br>
                    • Count carbohydrates accurately for meal dosing<br>
                    • Always carry fast-acting glucose (glucose tabs, juice)<br>
                    • Exercise with glucose monitoring and carb intake<br>
                    • Regular endocrinologist visits every 3 months<br>
                    • Target A1C <7.5% for most adults
                </div>
            </div>
        </div>
        """
    
    elif any(symptom in query_lower for symptom in ['type 2 diabetes', 't2dm', 'adult onset', 'insulin resistance']):
        return """
        <div class="enhanced-medical-response">
            <div style="background: linear-gradient(135deg, #dc2626, #991b1b); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🩺 Professional Medical Consultation: Type 2 Diabetes</h3>
            </div>
            <div style="background: #ffffff; padding: 20px; border-radius: 8px; border: 2px solid #dc2626; margin-top: 10px;">
                <strong style="color: #000000; font-size: 16px;">🎯 Diagnosis:</strong> Type 2 Diabetes Mellitus (Insulin Resistance)<br><br>
                
                <strong style="color: #000000; font-size: 16px;">💊 Oral Medications First-Line:</strong><br>
                <div style="margin-left: 20px; margin-bottom: 15px; background: #f8f9fa; padding: 15px; border-radius: 6px;">
                    <strong style="color: #000000;">1. Metformin + Lifestyle</strong> - Foundation Therapy<br>
                    <strong style="color: #d63384;">Dosage:</strong> 500mg BID with meals, titrate to 2000mg/day<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Weight neutral, cardio-protective, inexpensive<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> GI side effects, B12 deficiency, contraindicated in CKD<br><br>
                    
                    <strong style="color: #000000;">2. GLP-1 Agonists (if A1C >8.5% or weight loss needed)</strong><br>
                    <strong style="color: #d63384;">Semaglutide (Ozempic):</strong> 0.25mg weekly, titrate to 1-2mg<br>
                    <strong style="color: #d63384;">Liraglutide (Victoza):</strong> 0.6mg daily, titrate to 1.8mg<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Significant weight loss, cardio protection, low hypo risk<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Expensive, GI side effects, injections<br><br>
                    
                    <strong style="color: #000000;">3. SGLT2 Inhibitors (if CKD or heart disease)</strong><br>
                    <strong style="color: #d63384;">Empagliflozin (Jardiance):</strong> 10-25mg daily<br>
                    <strong style="color: #d63384;">Dapagliflozin (Farxiga):</strong> 10mg daily<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Renal protection, heart failure benefits, weight loss<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> UTI risk, genital infections, dehydration<br><br>
                    
                    <strong style="color: #000000;">4. DPP-4 Inhibitors (if elderly or hypo risk concern)</strong><br>
                    <strong style="color: #d63384;">Sitagliptin (Januvia):</strong> 100mg daily<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Well-tolerated, minimal hypo, weight neutral<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Limited efficacy, expensive, pancreatitis risk
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #ffc107;">
                    <strong style="color: #856404;">🚨 When to Start Insulin:</strong><br>
                    • A1C >10% at diagnosis<br>
                    • Fasting glucose >250mg/dL with symptoms<br>
                    • Failure of 2-3 oral agents<br>
                    • Significant weight loss or catabolic state<br>
                    • Acute illness or surgery
                </div>
                
                <div style="background: #d1ecf1; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #17a2b8;">
                    <strong style="color: #0c5460;">💡 Type 2 Management:</strong><br>
                    • Lose 5-10% body weight through diet and exercise<br>
                    • Mediterranean or DASH diet pattern<br>
                    • 150 minutes moderate exercise weekly + strength training<br>
                    • Monitor A1C every 3-6 months<br>
                    • Screen for complications annually<br>
                    • Target A1C <7% for most patients
                </div>
            </div>
        </div>
        """
    
    # Enhanced Disease Detection with comprehensive symptom matching
    elif 'fever' in query_lower or 'temperature' in query_lower:
        return """
        <div class="enhanced-medical-response">
            <div style="background: linear-gradient(135deg, #e74c3c, #c0392b); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🩺 Professional Medical Consultation: Fever Management</h3>
            </div>
            <div style="background: #ffffff; padding: 20px; border-radius: 8px; border: 2px solid #e74c3c; margin-top: 10px;">
                <strong style="color: #000000; font-size: 16px;">🎯 Diagnosis:</strong> Pyrexia (Fever)<br><br>
                
                <strong style="color: #000000; font-size: 16px;">💊 Prescription Medications:</strong><br>
                <div style="margin-left: 20px; margin-bottom: 15px; background: #f8f9fa; padding: 15px; border-radius: 6px;">
                    <strong style="color: #000000;">1. Acetaminophen (Tylenol)</strong><br>
                    <strong style="color: #d63384;">Dosage:</strong> 500-1000mg every 6 hours PRN<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Minimal stomach irritation, safe for most patients<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Liver toxicity at high doses, limited anti-inflammatory effect<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 4000mg/24h<br><br>
                    
                    <strong style="color: #000000;">2. Ibuprofen (Advil, Motrin)</strong><br>
                    <strong style="color: #d63384;">Dosage:</strong> 400-600mg every 6-8 hours PRN<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Anti-inflammatory, effective for pain and fever<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Stomach irritation, kidney concerns, not for asthma patients<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 2400mg/24h<br><br>
                    
                    <strong style="color: #000000;">3. Aspirin</strong><br>
                    <strong style="color: #d63384;">Dosage:</strong> 325-650mg every 4-6 hours PRN (adults only)<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Anti-inflammatory, antiplatelet effects<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Reye's syndrome risk in children, stomach bleeding<br>
                    <strong style="color: #ffc107;">⚠️ Contraindications:</strong> Children, pregnancy, bleeding disorders
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #ffc107;">
                    <strong style="color: #856404;">🚨 Red Flags - Seek ER if:</strong><br>
                    • Fever >103°F (39.4°C)<br>
                    • Stiff neck and severe headache<br>
                    • Confusion or altered mental status<br>
                    • Difficulty breathing or chest pain<br>
                    • Seizures or loss of consciousness
                </div>
                
                <div style="background: #d1ecf1; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #17a2b8;">
                    <strong style="color: #0c5460;">💡 Professional Tips:</strong><br>
                    • Stay well-hydrated with water/electrolyte solutions<br>
                    • Use cool compresses for comfort<br>
                    • Monitor temperature every 4 hours<br>
                    • Rest and avoid strenuous activity
                </div>
            </div>
        </div>
        """
    
    elif 'headache' in query_lower:
        return """
        <div class="enhanced-medical-response">
            <div style="background: linear-gradient(135deg, #9b59b6, #8e44ad); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🩺 Professional Medical Consultation: Headache Management</h3>
            </div>
            <div style="background: #ffffff; padding: 20px; border-radius: 8px; border: 2px solid #9b59b6; margin-top: 10px;">
                <strong style="color: #000000; font-size: 16px;">🎯 Diagnosis:</strong> Cephalgia (Headache)<br><br>
                
                <strong style="color: #000000; font-size: 16px;">💊 Prescription Medications:</strong><br>
                <div style="margin-left: 20px; margin-bottom: 15px; background: #f8f9fa; padding: 15px; border-radius: 6px;">
                    <strong style="color: #000000;">1. Sumatriptan (Imitrex)</strong> - For Migraines<br>
                    <strong style="color: #d63384;">Dosage:</strong> 50-100mg PO at onset, may repeat once after 2 hours<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Highly effective for migraines, rapid onset<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Chest tightness, dizziness, not for cardiac patients<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 200mg/24h<br><br>
                    
                    <strong style="color: #000000;">2. Rizatriptan (Maxalt)</strong> - For Migraines<br>
                    <strong style="color: #d63384;">Dosage:</strong> 5-10mg PO at onset<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Fastest acting triptan, available as wafer<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Expensive, similar side effects to sumatriptan<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 30mg/24h<br><br>
                    
                    <strong style="color: #000000;">3. Naproxen Sodium (Aleve)</strong> - For Tension/Inflammatory<br>
                    <strong style="color: #d63384;">Dosage:</strong> 220-550mg every 12 hours PRN<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Long-lasting, good for inflammatory headaches<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> GI bleeding risk, kidney concerns<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 1100mg/24h<br><br>
                    
                    <strong style="color: #000000;">4. Acetaminophen (Tylenol)</strong> - For Mild/Moderate<br>
                    <strong style="color: #d63384;">Dosage:</strong> 500-1000mg every 6 hours PRN<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Safe for most patients, minimal side effects<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Limited anti-inflammatory effect<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 4000mg/24h
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #ffc107;">
                    <strong style="color: #856404;">🚨 Red Flags - Seek ER if:</strong><br>
                    • Worst headache of your life ("thunderclap")<br>
                    • Fever + stiff neck (meningitis signs)<br>
                    • Neurological symptoms (weakness, vision changes)<br>
                    • Headache after head trauma<br>
                    • Progressive worsening over days
                </div>
                
                <div style="background: #d1ecf1; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #17a2b8;">
                    <strong style="color: #0c5460;">💡 Professional Tips:</strong><br>
                    • Identify and avoid headache triggers<br>
                    • Maintain regular sleep schedule<br>
                    • Stay hydrated and manage stress<br>
                    • Consider preventive therapy for frequent headaches
                </div>
            </div>
        </div>
        """
    
    elif 'cough' in query_lower or 'cold' in query_lower:
        return """
        <div class="enhanced-medical-response">
            <div style="background: linear-gradient(135deg, #3498db, #2980b9); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🩺 Professional Medical Consultation: Respiratory Infection</h3>
            </div>
            <div style="background: #ffffff; padding: 20px; border-radius: 8px; border: 2px solid #3498db; margin-top: 10px;">
                <strong style="color: #000000; font-size: 16px;">🎯 Diagnosis:</strong> Upper Respiratory Tract Infection<br><br>
                
                <strong style="color: #000000; font-size: 16px;">💊 Prescription Medications:</strong><br>
                <div style="margin-left: 20px; margin-bottom: 15px; background: #f8f9fa; padding: 15px; border-radius: 6px;">
                    <strong style="color: #000000;">1. Dextromethorphan (Robitussin DM)</strong> - Cough Suppressant<br>
                    <strong style="color: #d63384;">Dosage:</strong> 10-20mg every 4-6 hours PRN<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Effective for dry cough, non-drowsy formulation<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Dizziness, constipation, abuse potential<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 120mg/24h<br><br>
                    
                    <strong style="color: #000000;">2. Guaifenesin (Mucinex)</strong> - Expectorant<br>
                    <strong style="color: #d63384;">Dosage:</strong> 200-400mg every 4-6 hours PRN<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Helps clear mucus, safe for most patients<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Can cause nausea, requires adequate hydration<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 2400mg/24h<br><br>
                    
                    <strong style="color: #000000;">3. Pseudoephedrine (Sudafed)</strong> - Decongestant<br>
                    <strong style="color: #d63384;">Dosage:</strong> 30-60mg every 4-6 hours PRN<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Powerful nasal decongestion, reduces sinus pressure<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Increases blood pressure, insomnia, behind pharmacy counter<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 240mg/24h<br><br>
                    
                    <strong style="color: #000000;">4. Acetaminophen (Tylenol)</strong> - Pain/Fever Relief<br>
                    <strong style="color: #d63384;">Dosage:</strong> 500-1000mg every 6 hours PRN<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Reduces fever and body aches, no respiratory depression<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Liver toxicity at high doses<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 4000mg/24h
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #ffc107;">
                    <strong style="color: #856404;">🚨 Red Flags - Seek ER if:</strong><br>
                    • Difficulty breathing or shortness of breath<br>
                    • Chest pain or pressure<br>
                    • High fever >103°F lasting >3 days<br>
                    • Symptoms persist >7-10 days<br>
                    • Productive cough with colored phlegm
                </div>
                
                <div style="background: #d1ecf1; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #17a2b8;">
                    <strong style="color: #0c5460;">💡 Professional Tips:</strong><br>
                    • Rest and increase fluid intake significantly<br>
                    • Use humidifier to soothe airways<br>
                    • Avoid alcohol and smoking<br>
                    • Consider saline nasal spray for congestion
                </div>
            </div>
        </div>
        """
    
    elif 'pain' in query_lower:
        return """
        <div class="enhanced-medical-response">
            <div style="background: linear-gradient(135deg, #e67e22, #d35400); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🩺 Professional Medical Consultation: Pain Management</h3>
            </div>
            <div style="background: #ffffff; padding: 20px; border-radius: 8px; border: 2px solid #e67e22; margin-top: 10px;">
                <strong style="color: #000000; font-size: 16px;">🎯 Diagnosis:</strong> Pain Syndrome<br><br>
                
                <strong style="color: #000000; font-size: 16px;">💊 Prescription Medications:</strong><br>
                <div style="margin-left: 20px; margin-bottom: 15px; background: #f8f9fa; padding: 15px; border-radius: 6px;">
                    <strong style="color: #000000;">1. Oxycodone (Percocet)</strong> - Severe Pain<br>
                    <strong style="color: #d63384;">Dosage:</strong> 5-10mg PO q4-6h PRN for severe pain<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Potent pain relief, rapid onset<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> High addiction potential, respiratory depression, constipation<br>
                    <strong style="color: #ffc107;">⚠️ Schedule:</strong> Controlled substance, requires prescription<br><br>
                    
                    <strong style="color: #000000;">2. Hydrocodone/APAP (Vicodin)</strong> - Moderate-Severe Pain<br>
                    <strong style="color: #d63384;">Dosage:</strong> 5-10mg PO q4-6h PRN<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Effective for moderate pain, combination with acetaminophen<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Addiction risk, liver toxicity from acetaminophen<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> Consider acetaminophen limits (4000mg/24h)<br><br>
                    
                    <strong style="color: #000000;">3. Tramadol (Ultram)</strong> - Moderate Pain<br>
                    <strong style="color: #d63384;">Dosage:</strong> 50-100mg PO q6-8h PRN<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Lower addiction risk than opioids, dual mechanism<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Seizure risk, serotonin syndrome with antidepressants<br>
                    <strong style="color: #ffc107;">⚠️ Max Daily:</strong> 400mg/24h<br><br>
                    
                    <strong style="color: #000000;">4. Meloxicam (Mobic)</strong> - Inflammatory Pain<br>
                    <strong style="color: #d63384;">Dosage:</strong> 7.5-15mg PO daily<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Once daily, good for arthritis, less GI irritation<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Cardiovascular risks, kidney concerns<br>
                    <strong style="color: #ffc107;">⚠️ Duration:</strong> Not for acute pain, long-term use only
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #ffc107;">
                    <strong style="color: #856404;">🚨 Red Flags - Seek ER if:</strong><br>
                    • Severe, sudden, or traumatic pain<br>
                    • Pain accompanied by neurological symptoms<br>
                    • Chest pain or abdominal pain<br>
                    • Fever with pain<br>
                    • Pain not responding to medication
                </div>
                
                <div style="background: #d1ecf1; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #17a2b8;">
                    <strong style="color: #0c5460;">💡 Professional Tips:</strong><br>
                    • Start with lowest effective dose<br>
                    • Use multimodal pain management when possible<br>
                    • Monitor for side effects and dependency<br>
                    • Consider non-pharmacological options (PT, heat/cold)
                </div>
            </div>
        </div>
        """
    
    else:
        return """
        <div class="enhanced-medical-response">
            <div style="background: linear-gradient(135deg, #27ae60, #229954); padding: 20px; border-radius: 12px; color: white;">
                <h3 style="color: white; margin-bottom: 15px;">🩺 Professional Medical Consultation</h3>
            </div>
            <div style="background: #ffffff; padding: 20px; border-radius: 8px; border: 2px solid #27ae60; margin-top: 10px;">
                <strong style="color: #000000; font-size: 16px;">🎯 Assessment:</strong> General Medical Evaluation<br><br>
                
                <strong style="color: #000000; font-size: 16px;">💊 Common Prescription Categories:</strong><br>
                <div style="margin-left: 20px; margin-bottom: 15px; background: #f8f9fa; padding: 15px; border-radius: 6px;">
                    <strong style="color: #000000;">1. Antibiotics</strong><br>
                    <strong style="color: #d63384;">• Amoxicillin</strong> 500mg TID x 7-10 days for bacterial infections<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Broad spectrum, well-tolerated, safe for pregnancy<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> GI upset, allergic reactions, antibiotic resistance<br><br>
                    
                    <strong style="color: #d63384;">• Azithromycin</strong> 500mg day 1, then 250mg days 2-5<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Short course, good for atypical infections<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> GI side effects, QT prolongation risk<br><br>
                    
                    <strong style="color: #000000;">2. Cardiovascular Medications</strong><br>
                    <strong style="color: #d63384;">• Lisinopril</strong> 10-40mg daily for hypertension<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Once daily, kidney protective, proven mortality benefit<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Dry cough, angioedema risk, hyperkalemia<br><br>
                    
                    <strong style="color: #d63384;">• Metoprolol</strong> 25-200mg daily for hypertension/angina<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Beta-blocker benefits, reduces cardiac workload<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Fatigue, bradycardia, masks hypoglycemia<br><br>
                    
                    <strong style="color: #000000;">3. Diabetes Medications</strong><br>
                    <strong style="color: #d63384;">• Metformin</strong> 500mg BID for type 2 diabetes<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> First-line therapy, weight neutral, cardiovascular benefits<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> GI upset, lactic acidosis risk (rare), contraindicated in renal failure<br><br>
                    
                    <strong style="color: #000000;">4. Anti-inflammatory Medications</strong><br>
                    <strong style="color: #d63384;">• Prednisone</strong> 5-60mg daily for inflammatory conditions<br>
                    <strong style="color: #28a745;">✅ Advantages:</strong> Potent anti-inflammatory, rapid onset<br>
                    <strong style="color: #dc3545;">❌ Disadvantages:</strong> Long-term side effects, immunosuppression, adrenal suppression
                </div>
                
                <div style="background: #fff3cd; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #ffc107;">
                    <strong style="color: #856404;">⚠️ Important Considerations:</strong><br>
                    • All medications require proper medical evaluation and prescription<br>
                    • Dosages depend on patient factors (age, weight, renal/hepatic function)<br>
                    • Monitor for side effects, drug interactions, and contraindications<br>
                    • Follow-up appointments essential for chronic conditions<br>
                    • Consider drug allergies and previous medication responses
                </div>
                
                <div style="background: #d1ecf1; padding: 15px; border-radius: 6px; margin-top: 15px; border-left: 4px solid #17a2b8;">
                    <strong style="color: #0c5460;">📞 Professional Consultation:</strong><br>
                    Please specify your symptoms for targeted treatment recommendations. This information is for educational purposes and should not replace professional medical advice.<br><br>
                    
                    <strong style="color: #0c5460;">🏥 When to Seek Immediate Care:</strong><br>
                    • Severe chest pain, shortness of breath, or neurological symptoms<br>
                    • High fever with confusion or severe headache<br>
                    • Uncontrolled bleeding or severe trauma<br>
                    • Suicidal thoughts or severe mental health crisis
                </div>
            </div>
        </div>
        """
