"""
🔍 Footer Form Debug Test
"""

from app import app

def debug_footer_form():
    """Debug footer form issues"""
    
    print("🔍 FOOTER FORM DEBUG TEST")
    print("=" * 50)
    
    with app.test_client() as client:
        # Get the homepage
        response = client.get('/')
        
        if response.status_code == 200:
            page_content = response.get_data(as_text=True)
            
            # Check for potential issues
            issues = []
            
            # Check for duplicate IDs
            if page_content.count('id="contactName"') > 1:
                issues.append("❌ Duplicate contactName ID")
            if page_content.count('id="contactEmail"') > 1:
                issues.append("❌ Duplicate contactEmail ID")
            if page_content.count('id="contactMessage"') > 1:
                issues.append("❌ Duplicate contactMessage ID")
            
            # Check for form structure
            if 'quickContactForm' not in page_content:
                issues.append("❌ Missing quickContactForm ID")
            
            # Check for JavaScript conflicts
            if page_content.count('DOMContentLoaded') > 2:
                issues.append("⚠️ Multiple DOMContentLoaded listeners")
            
            # Check for CSS conflicts
            if 'pointer-events' in page_content and 'none' in page_content:
                issues.append("❌ CSS pointer-events disabled")
            
            # Check for readonly attributes
            if 'readonly' in page_content and 'contactName' in page_content:
                issues.append("❌ Contact form fields marked as readonly")
            
            print("🔍 FORM ANALYSIS RESULTS:")
            print(f"Status: {'✅ OK' if not issues else '⚠️ ISSUES FOUND'}")
            
            if issues:
                for issue in issues:
                    print(f"  {issue}")
            else:
                print("✅ No structural issues found")
                print("🔍 Possible causes:")
                print("  • CSS z-index conflicts")
                print("  • JavaScript event conflicts")
                print("  • Bootstrap form validation override")
                print("  • Browser console errors")
            
            print()
            print("🛠️ QUICK FIXES TO TRY:")
            print("1. Check browser console (F12) for JavaScript errors")
            print("2. Try clicking directly on form fields")
            print("3. Check if other elements are overlapping")
            print("4. Test in different browsers")
            print("5. Disable browser extensions temporarily")
            
        else:
            print(f"❌ Failed to load page: {response.status_code}")
    
    print()
    print("🌐 Test the form manually at: http://localhost:5000")
    print("📱 Use browser developer tools to inspect elements")

if __name__ == "__main__":
    debug_footer_form()
