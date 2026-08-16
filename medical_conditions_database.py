"""
A-Z Medical Conditions and Medications Database
Comprehensive database of medical conditions with specific drug treatments and pediatric notes
"""

MEDICAL_CONDITIONS_DB = {
    "A": {
        "condition": "Atopic Dermatitis (Eczema)",
        "medications": ["Hydrocortisone", "Dupilumab"],
        "pediatric_note": "Kids often use milder steroid creams to avoid skin thinning.",
        "category": "Dermatology",
        "description": "Chronic inflammatory skin condition causing dry, itchy, and inflamed skin",
        "treatment_approach": "Topical corticosteroids for mild cases, biologics for severe cases"
    },
    "B": {
        "condition": "Bipolar Disorder",
        "medications": ["Lithium", "Quetiapine"],
        "pediatric_note": "Dosages are strictly monitored via blood tests.",
        "category": "Psychiatry",
        "description": "Mental health disorder characterized by extreme mood swings",
        "treatment_approach": "Mood stabilizers and antipsychotics with regular monitoring"
    },
    "C": {
        "condition": "Cystic Fibrosis",
        "medications": ["Ivacaftor", "Pancrelipase"],
        "pediatric_note": "Focuses on clearing thick mucus from lungs and aiding digestion.",
        "category": "Pulmonology",
        "description": "Genetic disorder affecting mucus and sweat glands",
        "treatment_approach": "CFTR modulators and pancreatic enzyme replacement"
    },
    "D": {
        "condition": "Dyslipidemia",
        "medications": ["Atorvastatin", "Ezetimibe"],
        "pediatric_note": "Rare in children unless hereditary (Familial Hypercholesterolemia).",
        "category": "Cardiology",
        "description": "Abnormal levels of lipids in the blood",
        "treatment_approach": "Statins and cholesterol absorption inhibitors"
    },
    "E": {
        "condition": "Endometriosis",
        "medications": ["Norethindrone", "GnRH agonists"],
        "pediatric_note": "Hormonal therapy to manage chronic pelvic pain.",
        "category": "Gynecology",
        "description": "Painful disorder where tissue similar to uterine lining grows outside uterus",
        "treatment_approach": "Hormonal therapies to suppress endometrial growth"
    },
    "F": {
        "condition": "Folliculitis",
        "medications": ["Mupirocin", "Cephalexin"],
        "pediatric_note": "Common in kids due to friction or sweat; treated with topical antibiotics.",
        "category": "Dermatology",
        "description": "Inflammation of hair follicles causing small red bumps or white-headed pimples",
        "treatment_approach": "Topical and oral antibiotics depending on severity"
    },
    "G": {
        "condition": "Gout",
        "medications": ["Allopurinol", "Colchicine"],
        "pediatric_note": "A form of arthritis caused by uric acid buildup.",
        "category": "Rheumatology",
        "description": "Inflammatory arthritis caused by uric acid crystal deposition in joints",
        "treatment_approach": "Urate-lowering therapy and anti-inflammatory medications"
    },
    "H": {
        "condition": "Hypoglycemia",
        "medications": ["Glucagon", "Dextrose"],
        "pediatric_note": "Critical for \"low sugar\" emergencies in diabetic patients.",
        "category": "Endocrinology",
        "description": "Abnormally low blood glucose levels requiring immediate treatment",
        "treatment_approach": "Emergency glucose administration and glucagon injections"
    },
    "I": {
        "condition": "Impetigo",
        "medications": ["Retapamulin", "Cephalexin"],
        "pediatric_note": "Highly contagious skin infection common in schools/daycare.",
        "category": "Dermatology",
        "description": "Contagious bacterial skin infection causing red sores and blisters",
        "treatment_approach": "Topical and oral antibiotics to prevent spread"
    },
    "J": {
        "condition": "Juvenile Idiopathic Arthritis",
        "medications": ["Naproxen", "Methotrexate"],
        "pediatric_note": "Chronic joint inflammation starting before age 16.",
        "category": "Rheumatology",
        "description": "Autoimmune arthritis affecting children under 16",
        "treatment_approach": "NSAIDs and disease-modifying antirheumatic drugs"
    },
    "K": {
        "condition": "Kawasaki Disease",
        "medications": ["IVIG", "Aspirin"],
        "pediatric_note": "Primarily affects children; treats inflammation of blood vessels.",
        "category": "Pediatrics",
        "description": "Childhood illness causing inflammation in blood vessels throughout body",
        "treatment_approach": "Intravenous immunoglobulin and high-dose aspirin"
    },
    "L": {
        "condition": "Lyme Disease",
        "medications": ["Doxycycline", "Amoxicillin"],
        "pediatric_note": "Doxycycline is now used in children for short durations if needed.",
        "category": "Infectious Disease",
        "description": "Bacterial infection transmitted by ticks causing rash and flu-like symptoms",
        "treatment_approach": "Antibiotics tailored to age and disease stage"
    },
    "M": {
        "condition": "Multiple Sclerosis (MS)",
        "medications": ["Interferon beta-1a", "Ocrelizumab"],
        "pediatric_note": "Modern treatments focus on slowing nerve damage.",
        "category": "Neurology",
        "description": "Autoimmune disease affecting central nervous system",
        "treatment_approach": "Disease-modifying therapies to reduce relapses"
    },
    "N": {
        "condition": "Narcolepsy",
        "medications": ["Modafinil", "Sodium Oxybate"],
        "pediatric_note": "Helps manage sudden sleep attacks and daytime drowsiness.",
        "category": "Neurology",
        "description": "Chronic sleep disorder causing overwhelming daytime drowsiness",
        "treatment_approach": "Stimulants and sodium oxybate for symptom management"
    },
    "O": {
        "condition": "Otitis Media (Ear Infection)",
        "medications": ["Amoxicillin", "Cefdinir"],
        "pediatric_note": "The most common reason for antibiotic prescriptions in kids.",
        "category": "Otolaryngology",
        "description": "Middle ear infection common in children",
        "treatment_approach": "Antibiotics for bacterial infections, watchful waiting for mild cases"
    },
    "P": {
        "condition": "Pertussis (Whooping Cough)",
        "medications": ["Azithromycin"],
        "pediatric_note": "Vaccination (DTaP) is the primary prevention method.",
        "category": "Infectious Disease",
        "description": "Highly contagious respiratory infection causing severe coughing spells",
        "treatment_approach": "Macrolide antibiotics and supportive care"
    },
    "R": {
        "condition": "Rickets",
        "medications": ["Vitamin D", "Calcium"],
        "pediatric_note": "Softening of bones in children, usually due to deficiency.",
        "category": "Pediatrics",
        "description": "Bone disorder in children due to vitamin D or calcium deficiency",
        "treatment_approach": "Vitamin D and calcium supplementation"
    },
    "S": {
        "condition": "Sickle Cell Disease",
        "medications": ["Hydroxyurea", "Voxelotor"],
        "pediatric_note": "Helps prevent \"pain crises\" and increases healthy red blood cells.",
        "category": "Hematology",
        "description": "Genetic blood disorder causing abnormal hemoglobin",
        "treatment_approach": "Disease-modifying agents and supportive care"
    },
    "T": {
        "condition": "Type 1 Diabetes",
        "medications": ["Insulin Lispro", "Insulin Degludec"],
        "pediatric_note": "Unlike Type 2, this requires lifelong insulin as the pancreas fails.",
        "category": "Endocrinology",
        "description": "Autoimmune disease destroying insulin-producing cells",
        "treatment_approach": "Lifelong insulin therapy with multiple daily injections or pump"
    },
    "U": {
        "condition": "Urticaria (Hives)",
        "medications": ["Fexofenadine", "Diphenhydramine"],
        "pediatric_note": "Children often use liquid versions (e.g., Children's Benadryl).",
        "category": "Dermatology",
        "description": "Allergic skin reaction causing raised, itchy welts",
        "treatment_approach": "Antihistamines and avoidance of triggers"
    },
    "V": {
        "condition": "Vitiligo",
        "medications": ["Tacrolimus", "Ruxolitinib"],
        "pediatric_note": "Loss of skin pigment; treated with topical immune modulators.",
        "category": "Dermatology",
        "description": "Autoimmune condition causing loss of skin pigment",
        "treatment_approach": "Topical immunomodulators and phototherapy"
    },
    "W": {
        "condition": "Wilson's Disease",
        "medications": ["Penicillamine", "Zinc"],
        "pediatric_note": "A rare genetic disorder causing copper buildup in the liver/brain.",
        "category": "Hepatology",
        "description": "Genetic disorder causing copper accumulation in organs",
        "treatment_approach": "Copper chelation therapy and zinc supplementation"
    },
    "X": {
        "condition": "X-Linked Hypophosphatemia",
        "medications": ["Burosumab"],
        "pediatric_note": "A rare form of rickets that causes bone deformity.",
        "category": "Genetics",
        "description": "Rare genetic disorder causing phosphate wasting",
        "treatment_approach": "Monoclonal antibody therapy and phosphate supplementation"
    },
    "Y": {
        "condition": "Yellow Fever",
        "medications": ["Supportive care"],
        "pediatric_note": "Primarily managed via the Yellow Fever Vaccine before travel.",
        "category": "Infectious Disease",
        "description": "Viral hemorrhagic fever transmitted by mosquitoes",
        "treatment_approach": "Preventive vaccination and supportive care"
    },
    "Z": {
        "condition": "Zollinger-Ellison Syndrome",
        "medications": ["Pantoprazole", "Lansoprazole"],
        "pediatric_note": "Excessive stomach acid production; requires high-dose PPIs.",
        "category": "Gastroenterology",
        "description": "Rare condition causing tumors that produce excess stomach acid",
        "treatment_approach": "High-dose proton pump inhibitors and surgical treatment"
    },
    # Additional Important Conditions
    "RINGWORM": {
        "condition": "Ringworm (Tinea Infections)",
        "medications": ["Terbinafine", "Clotrimazole", "Miconazole", "Griseofulvin"],
        "pediatric_note": "Common in children; topical treatments preferred for mild cases, oral medications for extensive infections.",
        "category": "Dermatology",
        "description": "Fungal infection causing ring-shaped rash on skin, scalp, or nails",
        "treatment_approach": "Topical antifungals for localized infections, oral antifungals for extensive or scalp involvement"
    },
    "INFLUENZA": {
        "condition": "Influenza (Flu)",
        "medications": ["Oseltamivir", "Zanamivir", "Baloxavir", "Peramivir"],
        "pediatric_note": "Annual vaccination recommended for children 6 months and older; antivirals most effective within 48 hours of symptoms.",
        "category": "Infectious Disease",
        "description": "Viral respiratory infection causing fever, cough, body aches, and fatigue",
        "treatment_approach": "Antiviral medications within 48 hours of symptom onset, supportive care, and prevention through vaccination"
    },
    # CANCERS AND THEIR TYPES - COMPREHENSIVE CANCER DATABASE
    "BREAST_CANCER": {
        "condition": "Breast Cancer",
        "medications": ["Tamoxifen", "Anastrozole", "Trastuzumab", "Paclitaxel", "Doxorubicin", "Palbociclib", "Lapatinib", "Pertuzumab"],
        "pediatric_note": "Extremely rare in children; usually requires specialized pediatric oncology care.",
        "category": "Oncology",
        "description": "Malignant tumor originating in breast tissue, most common cancer in women",
        "treatment_approach": "Surgery, radiation therapy, chemotherapy, hormone therapy, targeted therapy, and immunotherapy based on cancer subtype and stage"
    },
    "LUNG_CANCER": {
        "condition": "Lung Cancer",
        "medications": ["Cisplatin", "Carboplatin", "Paclitaxel", "Erlotinib", "Pembrolizumab", "Gefitinib", "Crizotinib", "Osimertinib"],
        "pediatric_note": "Very rare in children; requires specialized pediatric oncology treatment.",
        "category": "Oncology",
        "description": "Malignant tumor in lung tissue, leading cause of cancer deaths worldwide. Includes NSCLC and SCLC.",
        "treatment_approach": "Surgery, radiation therapy, chemotherapy, targeted therapy, and immunotherapy based on cancer type (NSCLC vs SCLC) and molecular markers"
    },
    "COLORECTAL_CANCER": {
        "condition": "Colorectal Cancer",
        "medications": ["5-Fluorouracil", "Oxaliplatin", "Irinotecan", "Bevacizumab", "Cetuximab", "Regorafenib", "Panitumumab"],
        "pediatric_note": "Extremely rare in children; requires specialized pediatric oncology care.",
        "category": "Oncology",
        "description": "Cancer of the colon or rectum, third most common cancer worldwide",
        "treatment_approach": "Surgery, chemotherapy, radiation therapy, targeted therapy, and immunotherapy based on stage and molecular markers"
    },
    "PROSTATE_CANCER": {
        "condition": "Prostate Cancer",
        "medications": ["Leuprolide", "Bicalutamide", "Enzalutamide", "Docetaxel", "Abiraterone", "Apalutamide", "Degarelix"],
        "pediatric_note": "Does not occur in children as prostate gland develops during puberty.",
        "category": "Oncology",
        "description": "Cancer of the prostate gland, most common cancer in men",
        "treatment_approach": "Surgery, radiation therapy, hormone therapy, chemotherapy, and targeted therapy based on stage and risk"
    },
    "SKIN_CANCER": {
        "condition": "Skin Cancer (Melanoma and Non-melanoma)",
        "medications": ["Imiquimod", "5-Fluorouracil", "Dabrafenib", "Trametinib", "Nivolumab", "Pembrolizumab", "Vemurafenib"],
        "pediatric_note": "Rare in children but increasing; requires pediatric dermatologist and oncologist collaboration.",
        "category": "Dermatology/Oncology",
        "description": "Abnormal growth of skin cells, includes melanoma, basal cell carcinoma, and squamous cell carcinoma",
        "treatment_approach": "Surgical excision, topical treatments, immunotherapy, targeted therapy, and radiation therapy based on type and stage"
    },
    "LEUKEMIA": {
        "condition": "Leukemia",
        "medications": ["Imatinib", "Cytarabine", "Daunorubicin", "Prednisone", "Methotrexate", "Dasatinib", "Nilotinib", "Venetoclax"],
        "pediatric_note": "Most common childhood cancer; acute lymphoblastic leukemia has high cure rates in children with modern treatment.",
        "category": "Hematology/Oncology",
        "description": "Cancer of blood-forming tissues, includes ALL, AML, CLL, and CML",
        "treatment_approach": "Chemotherapy, targeted therapy, radiation therapy, stem cell transplantation, and immunotherapy based on leukemia type"
    },
    "LYMPHOMA": {
        "condition": "Lymphoma",
        "medications": ["Rituximab", "Cyclophosphamide", "Doxorubicin", "Vincristine", "Prednisone", "Brentuximab", "Nivolumab", "Ibrutinib"],
        "pediatric_note": "Common in children; Hodgkin lymphoma has excellent cure rates in pediatric patients.",
        "category": "Hematology/Oncology",
        "description": "Cancer of the lymphatic system, includes Hodgkin and non-Hodgkin lymphoma",
        "treatment_approach": "Chemotherapy, radiation therapy, immunotherapy, targeted therapy, and stem cell transplantation based on type and stage"
    },
    "BRAIN_CANCER": {
        "condition": "Brain Cancer (Glioma, Medulloblastoma, etc.)",
        "medications": ["Temozolomide", "Bevacizumab", "Carmustine", "Methotrexate", "Prednisone", "Lomustine", "Everolimus"],
        "pediatric_note": "Second most common childhood cancer; requires specialized pediatric neuro-oncology care.",
        "category": "Neurology/Oncology",
        "description": "Malignant tumors in brain tissue, includes glioblastoma, astrocytoma, medulloblastoma, and meningioma",
        "treatment_approach": "Surgery, radiation therapy, chemotherapy, targeted therapy, and immunotherapy based on tumor type and location"
    },
    "OVARIAN_CANCER": {
        "condition": "Ovarian Cancer",
        "medications": ["Paclitaxel", "Carboplatin", "Bevacizumab", "Olaparib", "Niraparib", "Topotecan", "Letrozole"],
        "pediatric_note": "Extremely rare in children; requires specialized pediatric gynecologic oncology.",
        "category": "Gynecology/Oncology",
        "description": "Cancer that begins in the ovaries, often called the 'silent killer'",
        "treatment_approach": "Surgery, chemotherapy, targeted therapy, maintenance therapy, and hormonal therapy based on stage and type"
    },
    "PANCREATIC_CANCER": {
        "condition": "Pancreatic Cancer",
        "medications": ["Gemcitabine", "FOLFIRINOX", "Erlotinib", "Nab-paclitaxel", "Pembrolizumab", "Oxaliplatin", "Irinotecan"],
        "pediatric_note": "Extremely rare in children; requires specialized pediatric oncology care.",
        "category": "Gastroenterology/Oncology",
        "description": "Cancer of the pancreas, often diagnosed at advanced stages",
        "treatment_approach": "Surgery, chemotherapy, radiation therapy, targeted therapy, and immunotherapy based on stage and resectability"
    },
    # ADDITIONAL CANCER TYPES FOR COMPREHENSIVE COVERAGE
    "BLADDER_CANCER": {
        "condition": "Bladder Cancer",
        "medications": ["Cisplatin", "Gemcitabine", "Methotrexate", "Vinblastine", "Doxorubicin", "Bacillus Calmette-Guérin (BCG)", "Atezolizumab"],
        "pediatric_note": "Extremely rare in children; requires specialized pediatric urologic oncology.",
        "category": "Urology/Oncology",
        "description": "Cancer that begins in the bladder, most common type of urinary tract cancer",
        "treatment_approach": "Surgery, intravesical therapy, chemotherapy, radiation therapy, and immunotherapy based on stage and grade"
    },
    "KIDNEY_CANCER": {
        "condition": "Kidney Cancer (Renal Cell Carcinoma)",
        "medications": ["Sunitinib", "Pazopanib", "Axitinib", "Cabozantinib", "Everolimus", "Nivolumab", "Lenvatinib"],
        "pediatric_note": "Rare in children; Wilms tumor is more common in pediatric kidney cancers.",
        "category": "Urology/Oncology",
        "description": "Cancer that originates in the kidneys, most commonly renal cell carcinoma",
        "treatment_approach": "Surgery, targeted therapy, immunotherapy, and radiation therapy based on stage and type"
    },
    "STOMACH_CANCER": {
        "condition": "Stomach Cancer (Gastric Cancer)",
        "medications": ["5-Fluorouracil", "Cisplatin", "Oxaliplatin", "Docetaxel", "Trastuzumab", "Ramucirumab", "Pembrolizumab"],
        "pediatric_note": "Extremely rare in children; requires specialized pediatric oncology care.",
        "category": "Gastroenterology/Oncology",
        "description": "Cancer that begins in the stomach lining",
        "treatment_approach": "Surgery, chemotherapy, radiation therapy, targeted therapy, and immunotherapy based on stage and HER2 status"
    },
    "LIVER_CANCER": {
        "condition": "Liver Cancer (Hepatocellular Carcinoma)",
        "medications": ["Sorafenib", "Lenvatinib", "Regorafenib", "Cabozantinib", "Ramucirumab", "Atezolizumab", "Bevacizumab"],
        "pediatric_note": "Rare in children; hepatoblastoma is more common in pediatric liver cancers.",
        "category": "Hepatology/Oncology",
        "description": "Cancer that begins in the liver cells",
        "treatment_approach": "Surgery, liver transplantation, targeted therapy, immunotherapy, and chemoembolization based on stage and liver function"
    },
    "ESOPHAGEAL_CANCER": {
        "condition": "Esophageal Cancer",
        "medications": ["5-Fluorouracil", "Cisplatin", "Oxaliplatin", "Docetaxel", "Trastuzumab", "Ramucirumab", "Pembrolizumab"],
        "pediatric_note": "Extremely rare in children; requires specialized pediatric oncology care.",
        "category": "Gastroenterology/Oncology",
        "description": "Cancer that occurs in the esophagus",
        "treatment_approach": "Surgery, chemotherapy, radiation therapy, targeted therapy, and immunotherapy based on stage and location"
    },
    "CERVICAL_CANCER": {
        "condition": "Cervical Cancer",
        "medications": ["Cisplatin", "Paclitaxel", "Topotecan", "Bevacizumab", "Pembrolizumab"],
        "pediatric_note": "Rare in children but can occur in adolescents; requires pediatric gynecologic oncology.",
        "category": "Gynecology/Oncology",
        "description": "Cancer that occurs in the cervix, often caused by HPV infection",
        "treatment_approach": "Surgery, radiation therapy, chemotherapy, targeted therapy, and immunotherapy based on stage"
    },
    "UTERINE_CANCER": {
        "condition": "Uterine Cancer (Endometrial Cancer)",
        "medications": ["Paclitaxel", "Carboplatin", "Doxorubicin", "Medroxyprogesterone", "Letrozole", "Pembrolizumab"],
        "pediatric_note": "Extremely rare in children; requires specialized pediatric gynecologic oncology.",
        "category": "Gynecology/Oncology",
        "description": "Cancer that begins in the uterus, most commonly endometrial cancer",
        "treatment_approach": "Surgery, radiation therapy, chemotherapy, hormonal therapy, and immunotherapy based on stage and type"
    },
    "THYROID_CANCER": {
        "condition": "Thyroid Cancer",
        "medications": ["Levothyroxine", "Radioactive Iodine", "Sorafenib", "Lenvatinib", "Vandetanib", "Cabozantinib"],
        "pediatric_note": "Can occur in children but has excellent prognosis with proper treatment.",
        "category": "Endocrinology/Oncology",
        "description": "Cancer that begins in the thyroid gland",
        "treatment_approach": "Surgery, radioactive iodine therapy, thyroid hormone therapy, and targeted therapy based on type and stage"
    },
    "HEAD_NECK_CANCER": {
        "condition": "Head and Neck Cancer",
        "medications": ["Cisplatin", "5-Fluorouracil", "Docetaxel", "Cetuximab", "Nivolumab", "Pembrolizumab"],
        "pediatric_note": "Rare in children; requires specialized pediatric head and neck oncology.",
        "category": "Otolaryngology/Oncology",
        "description": "Cancers that occur in the head and neck region, including mouth, throat, and larynx",
        "treatment_approach": "Surgery, radiation therapy, chemotherapy, targeted therapy, and immunotherapy based on location and stage"
    },
    "SARCOMA": {
        "condition": "Sarcoma (Soft Tissue and Bone)",
        "medications": ["Doxorubicin", "Ifosfamide", "Gemcitabine", "Docetaxel", "Pazopanib", "Trabectedin", "Eribulin"],
        "pediatric_note": "Can occur in children; requires specialized pediatric sarcoma treatment.",
        "category": "Orthopedics/Oncology",
        "description": "Cancer that begins in bone and soft tissues, includes osteosarcoma and soft tissue sarcomas",
        "treatment_approach": "Surgery, radiation therapy, chemotherapy, and targeted therapy based on type and location"
    },
    "MULTIPLE_MYELOMA": {
        "condition": "Multiple Myeloma",
        "medications": ["Bortezomib", "Lenalidomide", "Pomalidomide", "Carfilzomib", "Daratumumab", "Elotuzumab", "Ixazomib"],
        "pediatric_note": "Extremely rare in children; requires specialized pediatric oncology care.",
        "category": "Hematology/Oncology",
        "description": "Cancer of plasma cells in bone marrow",
        "treatment_approach": "Chemotherapy, targeted therapy, immunotherapy, stem cell transplantation, and supportive care"
    },
    "MELANOMA": {
        "condition": "Melanoma (Advanced Skin Cancer)",
        "medications": ["Dabrafenib", "Trametinib", "Vemurafenib", "Cobimetinib", "Nivolumab", "Pembrolizumab", "Ipilimumab"],
        "pediatric_note": "Rare in children but increasing incidence; requires pediatric dermatology and oncology.",
        "category": "Dermatology/Oncology",
        "description": "Aggressive form of skin cancer that develops from melanocytes",
        "treatment_approach": "Surgery, targeted therapy (BRAF/MEK inhibitors), immunotherapy, and radiation therapy based on stage and mutations"
    },
    "TESTICULAR_CANCER": {
        "condition": "Testicular Cancer",
        "medications": ["Cisplatin", "Etoposide", "Bleomycin", "Paclitaxel", "Ifosfamide", "Carboplatin"],
        "pediatric_note": "Most common cancer in young men; can occur in adolescents with excellent cure rates.",
        "category": "Urology/Oncology",
        "description": "Cancer that develops in the testicles",
        "treatment_approach": "Surgery, chemotherapy, radiation therapy, and stem cell transplantation based on type and stage"
    },
    # HIV/AIDS TREATMENTS
    "HIV": {
        "condition": "HIV (Human Immunodeficiency Virus)",
        "medications": ["Tenofovir", "Emtricitabine", "Dolutegravir", "Efavirenz", "Lamivudine", "Abacavir", "Raltegravir", "Darunavir"],
        "pediatric_note": "Children with HIV require pediatric formulations and dosing; early treatment crucial for normal development.",
        "category": "Infectious Disease",
        "description": "Virus that attacks the immune system, specifically CD4 cells (T cells)",
        "treatment_approach": "Antiretroviral therapy (ART) with combination of drugs to suppress viral replication"
    },
    "AIDS": {
        "condition": "AIDS (Acquired Immunodeficiency Syndrome)",
        "medications": ["Tenofovir", "Emtricitabine", "Dolutegravir", "Efavirenz", "Lamivudine", "Abacavir", "Raltegravir", "Darunavir", "Trimethoprim-sulfamethoxazole"],
        "pediatric_note": "Pediatric AIDS requires aggressive ART and prophylaxis against opportunistic infections; growth monitoring essential.",
        "category": "Infectious Disease",
        "description": "Late stage of HIV infection when the immune system is severely damaged",
        "treatment_approach": "Antiretroviral therapy, prophylaxis for opportunistic infections, and management of complications"
    }
}

# Search and retrieval functions
def search_medical_condition(condition_name):
    """Search for medical condition by name with enhanced matching"""
    condition_name = condition_name.lower().strip()
    
    # Special case matching first - highest priority for specific terms
    special_matches = {
        'ringworm': 'RINGWORM',
        'tinea': 'RINGWORM',
        'fungal infection': 'RINGWORM',
        'flu': 'INFLUENZA',
        'influenza': 'INFLUENZA',
        'cancer': 'BREAST_CANCER',  # Default to most common
        'tumor': 'BREAST_CANCER',
        'malignancy': 'BREAST_CANCER',
        'leukemia': 'LEUKEMIA',
        'blood cancer': 'LEUKEMIA',
        'lymphoma': 'LYMPHOMA',
        'brain tumor': 'BRAIN_CANCER',
        'skin cancer': 'SKIN_CANCER',
        'melanoma': 'MELANOMA',
        'lung cancer': 'LUNG_CANCER',
        'breast cancer': 'BREAST_CANCER',
        'prostate cancer': 'PROSTATE_CANCER',
        'colon cancer': 'COLORECTAL_CANCER',
        'colorectal cancer': 'COLORECTAL_CANCER',
        'ovarian cancer': 'OVARIAN_CANCER',
        'pancreatic cancer': 'PANCREATIC_CANCER',
        'bladder cancer': 'BLADDER_CANCER',
        'kidney cancer': 'KIDNEY_CANCER',
        'renal cancer': 'KIDNEY_CANCER',
        'stomach cancer': 'STOMACH_CANCER',
        'gastric cancer': 'STOMACH_CANCER',
        'liver cancer': 'LIVER_CANCER',
        'hepatic cancer': 'LIVER_CANCER',
        'esophageal cancer': 'ESOPHAGEAL_CANCER',
        'cervical cancer': 'CERVICAL_CANCER',
        'uterine cancer': 'UTERINE_CANCER',
        'endometrial cancer': 'UTERINE_CANCER',
        'thyroid cancer': 'THYROID_CANCER',
        'head and neck cancer': 'HEAD_NECK_CANCER',
        'head neck cancer': 'HEAD_NECK_CANCER',
        'sarcoma': 'SARCOMA',
        'bone cancer': 'SARCOMA',
        'multiple myeloma': 'MULTIPLE_MYELOMA',
        'myeloma': 'MULTIPLE_MYELOMA',
        'testicular cancer': 'TESTICULAR_CANCER',
        'hiv': 'HIV',
        'aids': 'AIDS',
        'human immunodeficiency virus': 'HIV',
        'acquired immunodeficiency syndrome': 'AIDS'
    }
    
    # Check special matches first
    for key, condition_key in special_matches.items():
        if condition_name == key or key in condition_name:
            return MEDICAL_CONDITIONS_DB.get(condition_key)
    
    # Direct exact matches next
    for letter, data in MEDICAL_CONDITIONS_DB.items():
        if condition_name == data['condition'].lower():
            return data
        if condition_name == letter.lower():
            return data
    
    # Multi-word phrase matching (for conditions like "lung cancer")
    if ' ' in condition_name:
        for letter, data in MEDICAL_CONDITIONS_DB.items():
            condition_lower = data['condition'].lower()
            if condition_name == condition_lower or condition_lower in condition_name:
                return data
    
    # Partial matches - but be more restrictive
    for letter, data in MEDICAL_CONDITIONS_DB.items():
        condition_lower = data['condition'].lower()
        
        # Only match if the condition name is contained in the query OR query is contained in condition name
        # But avoid matching single words that could appear in other conditions
        if condition_name in condition_lower and len(condition_name) > 4:
            return data
        
        # Check medications - but be more restrictive
        for med in data['medications']:
            if condition_name == med.lower() or med.lower() == condition_name:
                return data
    
    return None

def get_condition_by_letter(letter):
    """Get medical condition by letter"""
    letter = letter.upper().strip()
    if letter in MEDICAL_CONDITIONS_DB:
        return MEDICAL_CONDITIONS_DB[letter]
    return None

def get_all_conditions():
    """Get all medical conditions"""
    return [data['condition'] for data in MEDICAL_CONDITIONS_DB.values()]

def get_medications_for_condition(condition_name):
    """Get medications for specific condition"""
    condition = search_medical_condition(condition_name)
    if condition:
        return condition['medications']
    return []

def get_conditions_by_category(category):
    """Get conditions by medical category"""
    return [data for data in MEDICAL_CONDITIONS_DB.values() if data['category'] == category]

def get_all_categories():
    """Get all medical categories"""
    return list(set(data['category'] for data in MEDICAL_CONDITIONS_DB.values()))

def format_condition_info(condition_data):
    """Format condition information for display"""
    if not condition_data:
        return None
    
    return f"""
🏥 **Medical Condition Information**

📋 **Condition:** {condition_data['condition']}
🏷️ **Category:** {condition_data['category']}
📝 **Description:** {condition_data['description']}

💊 **Medications:**
{chr(10).join(f"• {med}" for med in condition_data['medications'])}

👶 **Pediatric Note:** {condition_data['pediatric_note']}

🎯 **Treatment Approach:** {condition_data['treatment_approach']}

⚠️ **Important:** Always consult a healthcare professional for proper diagnosis and treatment. This information is for educational purposes only.
    """

def generate_comprehensive_response(query):
    """Generate comprehensive response for medical condition queries"""
    query_lower = query.lower().strip()
    
    # Direct condition search
    condition = search_medical_condition(query_lower)
    if condition:
        return format_condition_info(condition)
    
    # Check if query contains condition keywords
    condition_keywords = [
        'ringworm', 'tinea', 'fungal', 'flu', 'influenza', 'cancer', 'tumor', 'malignancy',
        'leukemia', 'lymphoma', 'melanoma', 'carcinoma', 'sarcoma', 'breast', 'lung', 'prostate',
        'colon', 'ovarian', 'pancreatic', 'brain', 'skin', 'hiv', 'aids', 'immunodeficiency'
    ]
    
    for keyword in condition_keywords:
        if keyword in query_lower:
            condition = search_medical_condition(keyword)
            if condition:
                return format_condition_info(condition)
    
    # Check for specific cancer types
    cancer_types = ['breast cancer', 'lung cancer', 'skin cancer', 'prostate cancer', 
                   'colon cancer', 'colorectal cancer', 'ovarian cancer', 'pancreatic cancer',
                   'brain cancer', 'leukemia', 'lymphoma', 'melanoma', 'bladder cancer',
                   'kidney cancer', 'renal cancer', 'stomach cancer', 'gastric cancer',
                   'liver cancer', 'hepatic cancer', 'esophageal cancer', 'cervical cancer',
                   'uterine cancer', 'endometrial cancer', 'thyroid cancer', 'head and neck cancer',
                   'head neck cancer', 'sarcoma', 'bone cancer', 'multiple myeloma', 'myeloma',
                   'testicular cancer']
    
    for cancer_type in cancer_types:
        if cancer_type in query_lower:
            condition = search_medical_condition(cancer_type)
            if condition:
                return format_condition_info(condition)
    
    # Check for HIV/AIDS specific queries
    hiv_aids_terms = ['hiv', 'aids', 'human immunodeficiency virus', 'acquired immunodeficiency syndrome']
    for term in hiv_aids_terms:
        if term in query_lower:
            condition = search_medical_condition(term)
            if condition:
                return format_condition_info(condition)
    
    return None
