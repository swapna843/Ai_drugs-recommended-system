#!/usr/bin/env python3

import sys
sys.path.append('.')

try:
    from app import app, db
    from flask_bcrypt import Bcrypt
    
    print("=== ADMIN LOGIN TEST ===")
    
    with app.app_context():
        # Create database tables
        db.create_all()
        print('✅ Database tables created')
        
        # Check if admin user exists
        admin_user = User.query.filter_by(username='Admin').first()
        if admin_user:
            print(f'✅ Admin user found: {admin_user.username}')
            print(f'✅ Admin role: {admin_user.role}')
            
            # Test password verification
            bcrypt = Bcrypt()
            test_password = 'Admin123'
            
            # Check if stored password matches
            if bcrypt.check_password_hash(admin_user.password_hash, test_password):
                print('✅ Password verification: SUCCESS - Login should work!')
            else:
                print('❌ Password verification: FAILED')
                print(f'Stored hash: {admin_user.password_hash}')
                print(f'Test hash for "Admin123": {bcrypt.generate_password_hash(test_password).decode("utf-8")}')
        else:
            print('❌ Admin user NOT found')
            print('Creating admin user with username "Admin"...')
            
            # Create admin user if not exists
            admin = User(
                username='Admin',
                email='admin@example.com',
                role='admin'
            )
            admin.set_password('Admin123')
            db.session.add(admin)
            db.session.commit()
            print('✅ Admin user created: Admin/Admin123')
                
except Exception as e:
    print(f'❌ ERROR: {str(e)}')
    import traceback
    traceback.print_exc()
