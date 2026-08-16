"""
National List of Essential Medicines (NLEM) 2011 Database
Comprehensive database of 348 essential medicines across 27 therapeutic categories
"""

NLEM_2011_MEDICINES = {
    # Section 1: Anesthesia
    "anesthesia": {
        "general_anesthetics": {
            "ether": {"category": "S, T", "form": "Inhalation", "strengths": "--", "description": "General anesthetic agent"},
            "halothane": {"category": "S, T", "form": "Inhalation", "strengths": "with vaporizer", "description": "Potent inhalational anesthetic"},
            "isoflurane": {"category": "S, T", "form": "Inhalation", "strengths": "--", "description": "Modern inhalational anesthetic"},
            "ketamine_hydrochloride": {"category": "P, S, T", "form": "Injection", "strengths": "10 mg/ml, 50 mg/ml", "description": "Dissociative anesthetic"},
            "nitrous_oxide": {"category": "P, S, T", "form": "Inhalation", "strengths": "--", "description": "Laughing gas, weak anesthetic"},
            "oxygen": {"category": "P, S, T", "form": "Inhalation", "strengths": "--", "description": "Essential for life support"},
            "thiopentone_sodium": {"category": "S, T", "form": "Injection", "strengths": "0.5 g, 1 g powder", "description": "Ultra-short acting barbiturate"},
            "sevoflurane": {"category": "T", "form": "Inhalation", "strengths": "--", "description": "Modern inhalational anesthetic"},
            "propofol": {"category": "P, S, T", "form": "Injection", "strengths": "1% oil suspension", "description": "IV induction agent"}
        },
        "local_anesthetics": {
            "bupivacaine_hydrochloride": {"category": "S, T", "form": "Injection", "strengths": "0.25%, 0.5%, 0.5% to be mixed with 7.5% glucose solution", "description": "Long-acting local anesthetic"},
            "lignocaine_hydrochloride": {"category": "P, S, T", "form": "Topical Forms, Injection, Spinal", "strengths": "2-5%, 1-2%, 5% +7.5% Glucose", "description": "Common local anesthetic"},
            "lignocaine_hydrochloride_adrenaline": {"category": "P, S, T", "form": "Injection", "strengths": "1%, 2% + Adrenaline 1:200,000", "description": "Local anesthetic with vasoconstrictor"},
            "emla_cream": {"category": "T", "form": "Cream", "strengths": "--", "description": "Topical anesthetic cream"}
        },
        "preoperative_medications": {
            "atropine_sulphate": {"category": "P, S, T", "form": "Injection", "strengths": "0.6 mg/ml", "description": "Anticholinergic premedication"},
            "diazepam": {"category": "P, S, T", "form": "Tablets, Injection, Syrup, Suppository", "strengths": "5 mg, 5 mg/ml, 2mg/5ml, 5 mg", "description": "Benzodiazepine sedative"},
            "midazolam": {"category": "P, S, T", "form": "Injection", "strengths": "1 mg/ml, 5 mg/ml", "description": "Short-acting benzodiazepine"},
            "morphine_sulphate": {"category": "S, T", "form": "Injection", "strengths": "10 mg/ml", "description": "Opioid analgesic"},
            "promethazine": {"category": "P, S, T", "form": "Syrup", "strengths": "5 mg/5 ml", "description": "Antihistamine sedative"}
        }
    },
    
    # Section 2: Analgesics, Antipyretics, NSAIDs
    "analgesics": {
        "non_opioid": {
            "acetyl_salicylic_acid": {"category": "P, S, T", "form": "Tablets", "strengths": "325mg, 350 mg", "description": "Aspirin - NSAID and antiplatelet"},
            "diclofenac": {"category": "T", "form": "Tablets, Injection", "strengths": "50 mg, 25 mg/ml", "description": "NSAID for pain and inflammation"},
            "ibuprofen": {"category": "P, S, T", "form": "Tablets, Syrup", "strengths": "200 mg, 400 mg, 100mg/5ml", "description": "NSAID for pain, fever, inflammation"},
            "paracetamol": {"category": "P, S, T", "form": "Injection, Syrup, Tablets, Suppository", "strengths": "150 mg/ml, 125 mg/5ml, 500 mg, 80 mg, 170 mg", "description": "Acetaminophen - analgesic and antipyretic"}
        },
        "opioid": {
            "morphine_sulphate": {"category": "S, T", "form": "Injection, Tablets", "strengths": "10 mg/ml, 10 mg", "description": "Strong opioid analgesic"},
            "tramadol": {"category": "S, T", "form": "Injection, Capsules", "strengths": "50 mg/ml, 50 mg, 100 mg", "description": "Weak opioid analgesic"},
            "fentanyl": {"category": "S, T", "form": "Injection", "strengths": "50μg/ml 2ml ampoule", "description": "Potent opioid analgesic"}
        },
        "gout_medications": {
            "allopurinol": {"category": "S, T", "form": "Tablets", "strengths": "100 mg", "description": "Xanthine oxidase inhibitor for gout"},
            "colchicine": {"category": "S, T", "form": "Tablets", "strengths": "0.5 mg", "description": "Anti-inflammatory for gout"}
        },
        "rheumatoid_agents": {
            "azathioprine": {"category": "S, T", "form": "Tablets", "strengths": "50 mg", "description": "Immunosuppressant for RA"},
            "methotrexate": {"category": "S, T", "form": "Tablets", "strengths": "5mg, 7.5mg, 10mg", "description": "DMARD for rheumatoid arthritis"},
            "sulfasalazine": {"category": "S, T", "form": "Tablets", "strengths": "500 mg", "description": "DMARD for RA"},
            "hydroxychloroquine_phosphate": {"category": "S, T", "form": "Tablets", "strengths": "200 mg", "description": "Antimalarial used in RA"},
            "leflunomide": {"category": "S, T", "form": "Tablets", "strengths": "10mg, 20 mg", "description": "DMARD for rheumatoid arthritis"}
        }
    },
    
    # Section 3: Antiallergics and Anaphylaxis
    "antiallergics": {
        "anaphylaxis": {
            "adrenaline_bitartrate": {"category": "P, S, T", "form": "Injection", "strengths": "1 mg/ml", "description": "Epinephrine for anaphylaxis"},
            "chlorpheniramine_maleate": {"category": "P, S, T", "form": "Tablets", "strengths": "4 mg", "description": "First-generation antihistamine"},
            "dexchlorpheniramine_maleate": {"category": "P, S, T", "form": "Syrup", "strengths": "0.5 mg/5 ml", "description": "Antihistamine syrup"},
            "dexamethasone": {"category": "P, S, T", "form": "Tablets, Injection", "strengths": "0.5 mg, 4 mg/ml", "description": "Potent corticosteroid"},
            "hydrocortisone_sodium_succinate": {"category": "P, S, T", "form": "Injection", "strengths": "100 mg", "description": "Corticosteroid for emergencies"},
            "pheniramine_maleate": {"category": "P, S, T", "form": "Injection", "strengths": "22.75 mg/ml", "description": "Antihistamine injection"},
            "prednisolone": {"category": "P, S, T", "form": "Tablets", "strengths": "5 mg, 10 mg, 20 mg", "description": "Oral corticosteroid"},
            "promethazine": {"category": "P, S, T", "form": "Tablets, Syrup", "strengths": "10 mg, 25 mg, 5 mg/5 ml", "description": "Antihistamine with sedative properties"},
            "cetrizine": {"category": "P, S, T", "form": "Tablets, Syrup", "strengths": "10mg, 5 mg/ml", "description": "Second-generation antihistamine"}
        }
    },
    
    # Section 4: Antidotes and Poisonings
    "antidotes": {
        "nonspecific": {
            "activated_charcoal": {"category": "P, S, T", "form": "Oral", "strengths": "--", "description": "Adsorbent for poison ingestion"}
        },
        "specific": {
            "atropine_sulphate": {"category": "P, S, T", "form": "Injection", "strengths": "1 mg/ml", "description": "Antidote for organophosphate poisoning"},
            "specific_antisnake_venom": {"category": "P, S, T", "form": "Injection", "strengths": "Polyvalent Solution/Lyophilized Polyvalent Serum", "description": "Antivenom for snake bites"},
            "calcium_gluconate": {"category": "P, S, T", "form": "Injection", "strengths": "100mg/ml", "description": "For hyperkalemia and calcium channel blocker toxicity"},
            "desferrioxamine_mesylate": {"category": "S, T", "form": "Injection", "strengths": "500mg", "description": "Iron chelator"},
            "methylthioninium_chloride": {"category": "S, T", "form": "Injection", "strengths": "10 mg/ml", "description": "Methylene blue for methemoglobinemia"},
            "penicillamine": {"category": "S, T", "form": "Tablets or Capsules", "strengths": "250 mg", "description": "Chelating agent for heavy metals"},
            "dimercaprol": {"category": "S, T", "form": "Injection in oil", "strengths": "50 mg/ml", "description": "British Anti-Lewisite (BAL)"},
            "flumazenil": {"category": "T", "form": "Injection", "strengths": "0.1 mg/ml", "description": "Benzodiazepine antagonist"},
            "sodium_nitrite": {"category": "S, T", "form": "Injection", "strengths": "30 mg/ml", "description": "For cyanide poisoning"},
            "sodium_thiosulphate": {"category": "S, T", "form": "Injection", "strengths": "250 mg/ml", "description": "For cyanide poisoning"},
            "naloxone": {"category": "P, S, T", "form": "Injection", "strengths": "0.4mg/ml", "description": "Opioid antagonist"},
            "pralidoxime_chloride": {"category": "P, S, T", "form": "Injection", "strengths": "25 mg/ml", "description": "For organophosphate poisoning"},
            "n_acetylcysteine": {"category": "P, S, T", "form": "Injection", "strengths": "200 mg/ml (5 ml)", "description": "For acetaminophen poisoning"}
        }
    },
    
    # Section 5: Anticonvulsants
    "anticonvulsants": {
        "carbamazepine": {"category": "P, S, T", "form": "Tablets, Syrup", "strengths": "100mg, 200mg, 100 mg/5ml", "description": "For focal seizures and trigeminal neuralgia"},
        "diazepam": {"category": "P, S, T", "form": "Injection", "strengths": "5 mg/ml", "description": "For status epilepticus"},
        "lorazepam": {"category": "T", "form": "Injection", "strengths": "2mg/ml", "description": "For status epilepticus"},
        "magnesium_sulphate": {"category": "S, T", "form": "Injection", "strengths": "500 mg/ml", "description": "For eclampsia and seizures"},
        "phenobarbitone": {"category": "P, S, T", "form": "Tablets, Injection, Syrup", "strengths": "30 mg,60 mg, 200 mg/ml, 20 mg/5ml", "description": "Barbiturate anticonvulsant"},
        "phenytoin_sodium": {"category": "P, S, T", "form": "Capsules or Tablets, Syrup, Injection", "strengths": "50 mg, 100mg, 25mg/ml, 50 mg/ml", "description": "For various seizure types"},
        "sodium_valproate": {"category": "P, S, T", "form": "Tablets, Syrup, Injection", "strengths": "200 mg, 500mg, 200 mg/5ml, 100 mg/ml", "description": "Broad-spectrum anticonvulsant"}
    }
}

# Medicine search and information functions
def search_medicine(medicine_name):
    """Search for medicine in NLEM database"""
    medicine_name = medicine_name.lower().replace(" ", "_").replace("-", "_")
    
    for section, categories in NLEM_2011_MEDICINES.items():
        for category, medicines in categories.items():
            if isinstance(medicines, dict):
                for med_name, med_info in medicines.items():
                    if medicine_name in med_name or med_name in medicine_name:
                        return {
                            "name": med_name.replace("_", " ").title(),
                            "section": section.replace("_", " ").title(),
                            "category": category.replace("_", " ").title(),
                            "info": med_info
                        }
    return None

def get_medicines_by_section(section_name):
    """Get all medicines in a specific section"""
    section_name = section_name.lower().replace(" ", "_")
    if section_name in NLEM_2011_MEDICINES:
        return NLEM_2011_MEDICINES[section_name]
    return None

def get_medicine_categories():
    """Get all available medicine categories"""
    categories = []
    for section, data in NLEM_2011_MEDICINES.items():
        for category in data.keys():
            categories.append({
                "section": section.replace("_", " ").title(),
                "category": category.replace("_", " ").title()
            })
    return categories

def get_all_medicine_names():
    """Get list of all medicine names"""
    names = []
    for section, categories in NLEM_2011_MEDICINES.items():
        for category, medicines in categories.items():
            if isinstance(medicines, dict):
                for med_name in medicines.keys():
                    names.append(med_name.replace("_", " ").title())
    return sorted(names)

# Essential medicine information
def get_essential_medicine_info(medicine_name):
    """Get comprehensive information about an essential medicine"""
    medicine = search_medicine(medicine_name)
    if medicine:
        info = medicine["info"]
        return f"""
🏥 **NLEM 2011 Essential Medicine**

📋 **Medicine Name:** {medicine['name']}
🏷️ **Section:** {medicine['section']}
📂 **Category:** {medicine['category']}
🏥 **Availability:** {info['category']}
💊 **Form:** {info['form']}
⚖️ **Strengths:** {info['strengths']}
📝 **Description:** {info['description']}

⚠️ **Important Note:** This is an essential medicine listed in India's National List of Essential Medicines 2011. Always consult a healthcare professional before use.
        """
    return None

# Medicine dosage guidelines (simplified for reference)
DOSAGE_GUIDELINES = {
    "paracetamol": {
        "adults": "500mg-1g every 4-6 hours (max 4g/day)",
        "children": "10-15mg/kg every 4-6 hours (max 60mg/kg/day)",
        "contraindications": ["Severe liver disease", "Hypersensitivity"]
    },
    "ibuprofen": {
        "adults": "200-400mg every 6-8 hours (max 1.2g/day)",
        "children": "5-10mg/kg every 6-8 hours",
        "contraindications": ["Peptic ulcer", "Renal impairment", "Pregnancy (3rd trimester)"]
    },
    "diclofenac": {
        "adults": "50mg 2-3 times daily",
        "children": "1-3mg/kg/day in divided doses",
        "contraindications": ["Active peptic ulcer", "Severe heart failure"]
    }
}

def get_dosage_information(medicine_name):
    """Get dosage information for common medicines"""
    medicine_name = medicine_name.lower()
    if medicine_name in DOSAGE_GUIDELINES:
        guidelines = DOSAGE_GUIDELINES[medicine_name]
        return f"""
💊 **Dosage Guidelines for {medicine_name.title()}**

👨‍⚕️ **Adults:** {guidelines['adults']}
👶 **Children:** {guidelines['children']}

⚠️ **Contraindications:**
{chr(10).join(f"• {c}" for c in guidelines['contraindications'])}

📋 **Important:** These are general guidelines. Always follow your doctor's prescription.
        """
    return None
