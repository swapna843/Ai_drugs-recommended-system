#!/usr/bin/env python3
"""
Fix the load_user function indentation issue
"""

def fix_load_user():
    """Fix the load_user function indentation"""
    try:
        with open('app.py', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Fix the load_user function indentation
        fixed_content = content.replace(
            '@login_manager.user_loader\n    return User.query.get(int(user_id))',
            '@login_manager.user_loader\ndef load_user(user_id):\n    return User.query.get(int(user_id))'
        )
        
        with open('app.py', 'w', encoding='utf-8') as f:
            f.write(fixed_content)
        
        print("✅ Fixed load_user function indentation")
        return True
        
    except Exception as e:
        print(f"Error fixing load_user: {e}")
        return False

if __name__ == "__main__":
    fix_load_user()
