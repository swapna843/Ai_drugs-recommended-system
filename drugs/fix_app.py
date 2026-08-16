#!/usr/bin/env python3
"""
Fix the duplicate functions in app.py
"""

def fix_duplicate_functions():
    """Remove duplicate functions"""
    try:
        with open('app.py', 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Remove duplicate functions
        fixed_lines = []
        skip_lines = False
        
        for i, line in enumerate(lines):
            line_num = i + 1
            
            # Skip the first duplicate index function (lines 74-82)
            if 74 <= line_num <= 82:
                skip_lines = True
                continue
            
            # Skip the first duplicate register function (lines 394-440)
            if 394 <= line_num <= 440:
                skip_lines = True
                continue
            
            # If we're skipping and we hit the next function, stop skipping
            if skip_lines and line.startswith('@app.route'):
                skip_lines = False
            
            if not skip_lines:
                fixed_lines.append(line)
        
        with open('app.py', 'w', encoding='utf-8') as f:
            f.writelines(fixed_lines)
        
        print("✅ Removed duplicate functions")
        return True
        
    except Exception as e:
        print(f"Error removing duplicate functions: {e}")
        return False

if __name__ == "__main__":
    fix_duplicate_functions()
