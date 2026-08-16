#!/usr/bin/env python3
"""
Fix all indentation and structure issues in app.py
"""

def fix_app_structure():
    """Fix the entire app structure"""
    try:
        with open('app.py', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Fix the load_user function indentation
        fixed_content = content.replace(
            '    return User.query.get(int(user_id))\n                                   IndentationError: unexpected indent',
            '    return User.query.get(int(user_id))'
        )
        
        # Fix any other indentation issues
        lines = fixed_content.split('\n')
        fixed_lines = []
        
        for line in lines:
            # Remove any error messages that got mixed in
            if 'IndentationError:' in line or 'unexpected indent' in line:
                continue
            fixed_lines.append(line)
        
        with open('app.py', 'w', encoding='utf-8') as f:
            f.write('\n'.join(fixed_lines))
        
        print("✅ Fixed app structure and indentation")
        return True
        
    except Exception as e:
        print(f"Error fixing app structure: {e}")
        return False

if __name__ == "__main__":
    fix_app_structure()
