#!/usr/bin/env python3
"""
Fix the admin user creation issue
"""

def fix_admin_creation():
    """Fix the admin user creation"""
    try:
        with open('app.py', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Fix the admin user creation by removing the set_password call
        fixed_content = content.replace(
            "admin = User(username='admin', email='admin@example.com', role='admin')\n        admin.set_password('admin123')",
            "admin = User(username='admin', email='admin@example.com', role='admin')\n        admin.password_hash = bcrypt.generate_password_hash('admin123').decode('utf-8')"
        )
        
        with open('app.py', 'w', encoding='utf-8') as f:
            f.write(fixed_content)
        
        print("✅ Fixed admin user creation")
        return True
        
    except Exception as e:
        print(f"Error fixing admin creation: {e}")
        return False

if __name__ == "__main__":
    fix_admin_creation()
