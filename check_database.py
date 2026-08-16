#!/usr/bin/env python3

import sys
import os
sys.path.append('.')

print("=== DATABASE CHECK ===")

try:
    from app import app, db
    
    with app.app_context():
        print("1. Checking database connection...")
        
        # List all users
        all_users = User.query.all()
        print(f"   Total users: {len(all_users)}")
        
        # Find admin user
        admin_user = User.query.filter_by(username='Admin').first()
        if admin_user:
            print(f"2. ✅ Admin user found: {admin_user.username}")
            print(f"   Role: {admin_user.role}")
            print(f"   Created: {admin_user.created_at}")
            print(f"   Password hash: {admin_user.password_hash[:30]}...")
            
            # Test password
            from flask_bcrypt import Bcrypt
            bcrypt = Bcrypt()
            
            print("3. Testing password verification...")
            if bcrypt.check_password_hash(admin_user.password_hash, 'Admin123'):
                print("4. ✅ PASSWORD VERIFICATION: SUCCESS")
                print("   ==> Login should work!")
            else:
                print("4. ❌ PASSWORD VERIFICATION: FAILED")
                
                # Debug hash comparison
                stored_hash = admin_user.password_hash
                test_hash = bcrypt.generate_password_hash('Admin123').decode('utf-8')
                print(f"   Stored hash: {stored_hash}")
                print(f"   Expected hash: {test_hash}")
                print(f"   Hashes match: {stored_hash == test_hash}")
        else:
            print("2. ❌ Admin user NOT found")
            
            # Check for lowercase admin
            lowercase_admin = User.query.filter_by(username='admin').first()
            if lowercase_admin:
                print("3. ❌ Found lowercase 'admin' user (this might be the issue)")
            else:
                print("3. ✅ No lowercase 'admin' user found")
                
except Exception as e:
    print(f"❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
