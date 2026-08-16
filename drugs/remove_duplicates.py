#!/usr/bin/env python3
"""
Remove all duplicate functions from app.py
"""

def remove_all_duplicates():
    """Remove all duplicate functions"""
    try:
        with open('app.py', 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Keep only unique functions
        unique_lines = []
        seen_functions = set()
        skip_until_next_decorator = False
        
        for line in lines:
            # Check if this is a function definition
            if line.strip().startswith('def '):
                func_name = line.strip().split('(')[0].replace('def ', '')
                if func_name in seen_functions:
                    # Skip duplicate function
                    skip_until_next_decorator = True
                    continue
                seen_functions.add(func_name)
            
            # Skip everything until we find the next decorator
            if skip_until_next_decorator:
                if line.strip().startswith('@app.route'):
                    skip_until_next_decorator = False
                continue
            
            unique_lines.append(line)
        
        with open('app.py', 'w', encoding='utf-8') as f:
            f.writelines(unique_lines)
        
        print("✅ Removed all duplicate functions")
        return True
        
    except Exception as e:
        print(f"Error removing duplicates: {e}")
        return False

if __name__ == "__main__":
    remove_all_duplicates()
