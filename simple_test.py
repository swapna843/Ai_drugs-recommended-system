import sys
sys.path.append('.')

print("Testing database access...")

try:
    from app import app, db
    from flask_bcrypt import Bcrypt
    
    with app.app_context():
        # List all users
        all_users = User.query.all()
        print(f"Total users in database: {len(all_users)}")
        
        for user in all_users:
            print(f"User: {user.username} | Role: {user.role} | Created: {user.created_at}")
            
        # Check specifically for Admin user
        admin_user = User.query.filter_by(username='Admin').first()
        if admin_user:
            print(f"✅ Admin user found: {admin_user.username}")
            print(f"✅ Password hash exists: {admin_user.password_hash[:20]}...")
            
            # Test password
            bcrypt = Bcrypt()
            if bcrypt.check_password_hash(admin_user.password_hash, 'Admin123'):
                print("✅ PASSWORD VERIFICATION: SUCCESS")
            else:
                print("❌ PASSWORD VERIFICATION: FAILED")
        else:
            print("❌ Admin user NOT found")
            
except Exception as e:
    print(f"❌ ERROR: {str(e)}")
    import traceback
    traceback.print_exc()
