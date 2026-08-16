#!/usr/bin/env python3
"""
Fix the patient_dashboard function definition
"""

def fix_patient_dashboard():
    """Fix the patient_dashboard function"""
    try:
        with open('app.py', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Fix the patient_dashboard function definition
        fixed_content = content.replace(
            "@app.route('/patient/dashboard')\n@login_required\n    \"\"\"Patient dashboard page\"\"\"",
            "@app.route('/patient/dashboard')\n@login_required\ndef patient_dashboard():\n    \"\"\"Patient dashboard page\"\"\""
        )
        
        with open('app.py', 'w', encoding='utf-8') as f:
            f.write(fixed_content)
        
        print("✅ Fixed patient_dashboard function definition")
        return True
        
    except Exception as e:
        print(f"Error fixing patient_dashboard: {e}")
        return False

if __name__ == "__main__":
    fix_patient_dashboard()
