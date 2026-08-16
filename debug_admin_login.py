#!/usr/bin/env python3

import sys
import os
sys.path.append('.')

print("=== ADMIN LOGIN DEBUG ===")

try:
    from app import app, db
    from flask_bcrypt import Bcrypt
    from flask import session
    
    print("1. Testing imports...")
    
    with app.app_context():
        print("2. Testing database connection...")
        
        # Check if admin user exists
        admin_user = User.query.filter_by(username='Admin').first()
        if admin_user:
            print(f"3. ✅ Admin user found: {admin_user.username}")
            print(f"   Role: {admin_user.role}")
            print(f"   Created: {admin_user.created_at}")
            print(f"   Password hash: {admin_user.password_hash[:30]}...")
            
            # Test password verification
            bcrypt = Bcrypt()
            test_password = 'Admin123'
            
            print("4. Testing password verification...")
            if bcrypt.check_password_hash(admin_user.password_hash, test_password):
                print("5. ✅ Password verification: SUCCESS")
                print("   ==> Login should work!")
                
                # Test session creation
                print("6. Testing session creation...")
                # Simulate what login_user does
                session['user_id'] = admin_user.id
                session['username'] = admin_user.username
                session['role'] = admin_user.role
                print("7. ✅ Session created successfully")
                print(f"   Session data: {dict(session)}")
            else:
                print("5. ❌ Password verification: FAILED")
                print(f"   Stored hash: {admin_user.password_hash}")
                test_hash = bcrypt.generate_password_hash(test_password).decode('utf-8')
                print(f"   Test hash: {test_hash}")
                
                # Let's debug the hash comparison byte by byte
                stored_bytes = admin_user.password_hash.encode('utf-8') if isinstance(admin_user.password_hash, str) else admin_user.password_hash
                test_bytes = test_hash.encode('utf-8') if isinstance(test_hash, str) else test_hash
                print(f"   Stored bytes: {stored_bytes}")
                print(f"   Test bytes: {test_bytes}")
                print(f"   Bytes match: {stored_bytes == test_bytes}")
        else:
            print("3. ❌ Admin user NOT found in database")
            
            # List all users to debug
            print("8. Listing all users in database:")
            all_users = User.query.all()
            for i, user in enumerate(all_users):
                print(f"   {i+1}. Username: '{user.username}' | Role: '{user.role}' | Created: {user.created_at}")
                
except ImportError as e:
    print(f"❌ Import Error: {e}")
    print("   Possible causes:")
    print("   - Missing app.py or models.py")
    print("   - Python path issues")
    print("   - Missing dependencies")
except Exception as e:
    print(f"❌ Database Error: {e}")
    print("   Possible causes:")
    print("   - Database file permissions")
    print("   - SQLite database locked")
    print("   - Disk space issues")
    import traceback
    traceback.print_exc()
