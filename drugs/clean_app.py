#!/usr/bin/env python3
"""
Clean up the app.py file by removing all duplicates
"""

def clean_app_file():
    """Create a clean version of app.py"""
    try:
        with open('app.py', 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Split into lines and find unique functions
        lines = content.split('\n')
        unique_lines = []
        seen_functions = set()
        
        for line in lines:
            # Check if this is a function definition
            if line.strip().startswith('def '):
                func_name = line.strip().split('(')[0].replace('def ', '')
                if func_name in seen_functions:
                    # Skip duplicate function
                    continue
                seen_functions.add(func_name)
            
            unique_lines.append(line)
        
        # Write back the cleaned content
        with open('app.py', 'w', encoding='utf-8') as f:
            f.write('\n'.join(unique_lines))
        
        print("✅ Cleaned up duplicate functions")
        return True
        
    except Exception as e:
        print(f"Error cleaning app file: {e}")
        return False

if __name__ == "__main__":
    clean_app_file()
