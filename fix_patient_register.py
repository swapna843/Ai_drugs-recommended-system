#!/usr/bin/env python3
"""
Fix the patient_register function definition
"""

def fix_patient_register():
    """Fix the patient_register function"""
    try:
        with open('app.py', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Fix the patient_register function definition
        fixed_content = content.replace(
            "@app.route('/patient/register', methods=['GET', 'POST'])\n    \"\"\"Patient registration page\"\"\"",
            "@app.route('/patient/register', methods=['GET', 'POST'])\ndef patient_register():\n    \"\"\"Patient registration page\"\"\""
        )
        
        with open('app.py', 'w', encoding='utf-8') as f:
            f.write(fixed_content)
        
        print("✅ Fixed patient_register function definition")
        return True
        
    except Exception as e:
        print(f"Error fixing patient_register: {e}")
        return False

if __name__ == "__main__":
    fix_patient_register()
