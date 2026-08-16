#!/usr/bin/env python3
"""
Fix the broken User class in app.py
"""

def fix_user_class():
    """Fix the User class structure"""
    try:
        with open('app.py', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Fix the broken User class by adding proper method definitions
        fixed_content = content.replace(
            '    created_at = db.Column(db.DateTime, default=datetime.utcnow)\n    \n        self.password_hash = bcrypt.generate_password_hash(password).decode(\'utf-8\')\n    \n        return bcrypt.check_password_hash(self.password_hash, password)',
            '    created_at = db.Column(db.DateTime, default=datetime.utcnow)\n    \n    def set_password(self, password):\n        self.password_hash = bcrypt.generate_password_hash(password).decode(\'utf-8\')\n    \n    def check_password(self, password):\n        return bcrypt.check_password_hash(self.password_hash, password)'
        )
        
        with open('app.py', 'w', encoding='utf-8') as f:
            f.write(fixed_content)
        
        print("✅ Fixed User class structure")
        return True
        
    except Exception as e:
        print(f"Error fixing User class: {e}")
        return False

if __name__ == "__main__":
    fix_user_class()
