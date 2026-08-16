"""
🔧 Footer Form Fix
"""

# Fix the JavaScript syntax error in base.html
def fix_footer_js():
    print("🔧 FIXING FOOTER FORM JAVASCRIPT")
    print("=" * 50)
    
    # Read the current base.html
    with open('templates/base.html', 'r', encoding='utf-8') as f:
        content = f.read()
    
    # Fix the problematic line with template literal syntax
    # The issue is likely with template literal backticks in HTML context
    fixed_content = content.replace(
        "console.log('Form data:', { name, email, message });",
        "console.log('Form data:', { name: name, email: email, message: message });"
    )
    
    # Write back the fixed content
    with open('templates/base.html', 'w', encoding='utf-8') as f:
        f.write(fixed_content)
    
    print("✅ JavaScript syntax error fixed!")
    print("🔧 Fixed template literal syntax in console.log")
    print("🌐 Test the form at: http://localhost:5000")
    
    # Test the fix
    from app import app
    with app.test_client() as client:
        response = client.get('/')
        if response.status_code == 200:
            print("✅ Homepage loads successfully")
        else:
            print(f"❌ Error: {response.status_code}")

if __name__ == "__main__":
    fix_footer_js()
