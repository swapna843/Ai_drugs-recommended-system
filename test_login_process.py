#!/usr/bin/env python3

import sys
import os
sys.path.append('.')

print("=== COMPLETE LOGIN PROCESS TEST ===")

try:
    from app import app, db
    from flask_bcrypt import Bcrypt
    from flask import Flask, request, session
    from werkzeug.datastructures import ImmutableMultiDict
    
    # Create a test Flask app
    test_app = Flask(__name__)
    test_app.config['SECRET_KEY'] = 'test-secret-key'
    test_app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///test_admin.db'
    test_app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize test database
    from flask_sqlalchemy import SQLAlchemy
    test_db = SQLAlchemy(test_app)
    
    # Import User model (copy from app.py)
    class User(test_db.Model):
        id = test_db.Column(test_db.Integer, primary_key=True)
        username = test_db.Column(test_db.String(100), unique=True, nullable=False)
        email = test_db.Column(test_db.String(120), unique=True, nullable=False)
        password_hash = test_db.Column(test_db.String(255), nullable=False)
        role = test_db.Column(test_db.String(20), default='patient')
        created_at = test_db.Column(test_db.DateTime, default=None)
        
        def set_password(self, password):
            self.password_hash = Bcrypt(test_app).generate_password_hash(password).decode('utf-8')
        
        def check_password(self, password):
            return Bcrypt(test_app).check_password_hash(self.password_hash, password)
    
    print("1. Creating test database...")
    with test_app.app_context():
        test_db.create_all()
        
        # Create admin user
        print("2. Creating admin user...")
        admin_user = User(
            username='Admin',
            email='admin@example.com',
            role='admin'
        )
        admin_user.set_password('Admin123')
        test_db.session.add(admin_user)
        test_db.session.commit()
        print("3. ✅ Admin user created")
        
        # Test 1: Correct credentials
        print("4. Testing correct credentials...")
        with test_app.test_client() as client:
            response = client.post('/admin/login', data={
                'username': 'Admin',
                'password': 'Admin123',
                'csrf_token': 'test-token'
            })
            
            print(f"   Response status: {response.status_code}")
            print(f"   Response location: {response.location}")
            
            if response.status_code == 302:
                print("5. ✅ Login successful with correct credentials!")
            else:
                print("5. ❌ Login failed with correct credentials")
        
        # Test 2: Wrong password
        print("6. Testing wrong password...")
        with test_app.test_client() as client:
            response = client.post('/admin/login', data={
                'username': 'Admin',
                'password': 'WrongPassword',
                'csrf_token': 'test-token'
            })
            
            print(f"   Response status: {response.status_code}")
            if response.status_code == 302:
                print("6. ❌ Login succeeded with wrong password (BUG!)")
            else:
                print("6. ✅ Login correctly failed with wrong password")
        
        # Test 3: Wrong username
        print("7. Testing wrong username...")
        with test_app.test_client() as client:
            response = client.post('/admin/login', data={
                'username': 'WrongUser',
                'password': 'Admin123',
                'csrf_token': 'test-token'
            })
            
            print(f"   Response status: {response.status_code}")
            if response.status_code == 302:
                print("7. ❌ Login succeeded with wrong username (BUG!)")
            else:
                print("7. ✅ Login correctly failed with wrong username")
                
except Exception as e:
    print(f"❌ ERROR: {e}")
    import traceback
    traceback.print_exc()
