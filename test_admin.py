#!/usr/bin/env python3

import sys
import os
sys.path.append('.')

try:
    from app import app, db
    from flask_bcrypt import Bcrypt
    
    print("=== ADMIN LOGIN DEBUG TEST ===")
    
    with app.app_context():
        # Create database tables
        db.create_all()
        print('✅ Database tables created')
        
        # Check if admin user exists
        admin_user = User.query.filter_by(username='admin').first()
        if admin_user:
            print(f'✅ Admin user found: {admin_user.username}')
            print(f'✅ Admin role: {admin_user.role}')
            
            # Test password verification
            bcrypt = Bcrypt()
            test_password = 'admin123'
            
            # Generate test hash
            test_hash = bcrypt.generate_password_hash(test_password).decode('utf-8')
            print(f'Test hash for "admin123": {test_hash}')
            
            # Check if stored password matches
            if bcrypt.check_password_hash(admin_user.password_hash, test_password):
                print('✅ Password verification: SUCCESS')
            else:
                print('❌ Password verification: FAILED')
                print(f'Stored hash: {admin_user.password_hash}')
                print(f'expected: {test_hash}')
        else:
            print('❌ Admin user NOT found')
            
            # Create admin user if not exists
            if not admin_user:
                print('Creating admin user...')
                admin = User(
                    username='admin',
                    email='admin@example.com',
                    role='admin'
                )
                admin.set_password('admin123')
                db.session.add(admin)
                db.session.commit()
                print('✅ Admin user created')
                
except Exception as e:
    print(f'❌ ERROR: {str(e)}')
    import traceback
    traceback.print_exc()
