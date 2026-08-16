from flask import Flask, render_template, redirect, url_for, flash, request, jsonify, make_response
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager, UserMixin, login_user, logout_user, login_required, current_user
from flask_wtf import FlaskForm, CSRFProtect
from flask_bcrypt import Bcrypt
from wtforms import StringField, PasswordField, SubmitField, SelectField, IntegerField, BooleanField
from wtforms.validators import DataRequired, Length, Email, EqualTo, NumberRange, Regexp, Optional, ValidationError
from werkzeug.security import generate_password_hash, check_password_hash
import pandas as pd
import os
from datetime import datetime, timedelta
import json
from email_validator import validate_email, EmailNotValidError
import csv
import io
import pickle

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///drugs_recommender.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize extensions
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'patient_login'
login_manager.login_message_category = 'info'
csrf = CSRFProtect(app)

# User model
class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.String(20), default='patient')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Profile fields
    first_name = db.Column(db.String(100), default='')
    last_name = db.Column(db.String(100), default='')
    phone = db.Column(db.String(20), default='')
    date_of_birth = db.Column(db.Date, default=None)
    blood_type = db.Column(db.String(5), default='')
    allergies = db.Column(db.Text, default='')
    current_medications = db.Column(db.Text, default='')
    medical_conditions = db.Column(db.Text, default='')
    language = db.Column(db.String(10), default='en')
    notifications_enabled = db.Column(db.Boolean, default=True)
    data_sharing = db.Column(db.String(20), default='limited')
    privacy_level = db.Column(db.String(20), default='standard')
    last_login = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')
    
    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Forms
class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=4, max=20)])
    password = PasswordField('Password', validators=[DataRequired()])
    submit = SubmitField('Login')

class RegisterForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=4, max=20)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')

# Routes
@app.route('/')
def index():
    """Home page"""
    if current_user.is_authenticated:
        if current_user.role == 'admin':
            return redirect(url_for('dashboard'))
        else:
            return redirect(url_for('patient_dashboard'))
    return render_template('index.html')

# Load datasets and AI model
# Load drug data
try:
    drug_df = pd.read_excel('Drug_Recommendations_Dataset (1).xlsx')
    print(f"✅ Drug dataset loaded: {len(drug_df)} medications")
except Exception as e:
    print(f"Error loading drug data: {e}")
    drug_df = pd.DataFrame()

# Load final disease-drug mapping dataset
try:
    final_df = pd.read_csv('final.csv')
    print(f"✅ Final disease-drug dataset loaded: {len(final_df)} mappings")
    print(f"   - Unique diseases: {final_df['disease'].nunique()}")
    print(f"   - Unique drugs: {final_df['drug'].nunique()}")
except Exception as e:
    print(f"Error loading final dataset: {e}")
    final_df = pd.DataFrame()

# User Model
class User(db.Model, UserMixin):
    __tablename__ = "users"
    __table_args__ = {"extend_existing": True}
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(100), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password_hash = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(20), default='patient')
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    # Profile fields
    first_name = db.Column(db.String(100), default='')
    last_name = db.Column(db.String(100), default='')
    phone = db.Column(db.String(20), default='')
    date_of_birth = db.Column(db.Date, default=None)
    blood_type = db.Column(db.String(5), default='')
    allergies = db.Column(db.Text, default='')
    current_medications = db.Column(db.Text, default='')
    medical_conditions = db.Column(db.Text, default='')
    language = db.Column(db.String(10), default='en')
    notifications_enabled = db.Column(db.Boolean, default=True)
    data_sharing = db.Column(db.String(20), default='limited')
    privacy_level = db.Column(db.String(20), default='standard')
    last_login = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_password(self, password):
        self.password_hash = bcrypt.generate_password_hash(password).decode('utf-8')
    
    def check_password(self, password):
        return bcrypt.check_password_hash(self.password_hash, password)

# Login Manager
@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Forms
class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=20)])
    password = PasswordField('Password', validators=[DataRequired()])
    remember = BooleanField('Remember Me')
    submit = SubmitField('Login')

class RegisterForm(FlaskForm):
    first_name = StringField('First Name', validators=[DataRequired(), Length(min=2, max=50)])
    last_name = StringField('Last Name', validators=[DataRequired(), Length(min=2, max=50)])
    username = StringField('Username', validators=[DataRequired(), Length(min=3, max=20)])
    email = StringField('Email', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password')])
    submit = SubmitField('Register')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    flash('You have been logged out.', 'info')
    return redirect(url_for('index'))

@app.route('/dashboard')
@login_required
def dashboard():
    if current_user.role == 'admin':
        return redirect(url_for('admin_dashboard'))
    elif current_user.role == 'patient':
        return redirect(url_for('patient_dashboard'))
    else:
        return redirect(url_for('index'))

@app.route('/patient/login', methods=['GET', 'POST'])
def patient_login():
    """Patient login page"""
    if current_user.is_authenticated:
        return redirect(url_for('patient_dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and bcrypt.check_password_hash(user.password_hash, form.password.data):
            login_user(user)
            next_page = request.args.get('next')
            return redirect(next_page or url_for('patient_dashboard'))
        else:
            flash('Invalid username or password', 'danger')
    
    return render_template('patient/login.html', form=form)

@app.route('/patient/register', methods=['GET', 'POST'])
def patient_register():
    """Patient registration page"""
    if current_user.is_authenticated:
        return redirect(url_for('patient_dashboard'))
    
    form = RegisterForm()
    if form.validate_on_submit():
        # Check if username already exists
        if User.query.filter_by(username=form.username.data).first():
            flash('Username already exists', 'danger')
            return render_template('patient/register.html', form=form)
        
        # Check if email already exists
        if User.query.filter_by(email=form.email.data).first():
            flash('Email already exists', 'danger')
            return render_template('patient/register.html', form=form)
        
        # Create new user
        new_user = User(
            username=form.username.data,
            email=form.email.data,
            password_hash=bcrypt.generate_password_hash(form.password.data).decode('utf-8'),
            role='patient',
            created_at=datetime.utcnow()
        )
        
        db.session.add(new_user)
        db.session.commit()
        
        flash('Registration successful! Please log in.', 'success')
        return redirect(url_for('patient_login'))
    
    return render_template('patient/register.html', form=form)

@app.route('/test')
def test_page():
    """Test page to verify system functionality"""
    return render_template('test.html')

@app.route('/patient/medication-search')
@login_required
def medication_search():
    """Medication search page"""
    if current_user.role != 'patient':
        flash('Access denied. Patient role required.', 'danger')
        return redirect(url_for('dashboard'))
    
    return render_template('patient/medication_search.html')

@app.route('/patient/profile')
@login_required
def patient_profile():
    """Patient profile page"""
    if current_user.role != 'patient':
        flash('Access denied. Patient role required.', 'danger')
        return redirect(url_for('dashboard'))
    
    return render_template('patient/profile.html')

@app.route('/patient/update-profile', methods=['POST'])
@login_required
def update_profile():
    """Update patient profile information"""
    if current_user.role != 'patient':
        return jsonify({'success': False, 'message': 'Access denied'}), 403
    
    try:
        # Get form data
        data = request.get_json()
        
        # Update user profile fields
        if 'first_name' in data:
            current_user.first_name = data['first_name']
        if 'last_name' in data:
            current_user.last_name = data['last_name']
        if 'phone' in data:
            current_user.phone = data['phone']
        if 'date_of_birth' in data and data['date_of_birth']:
            try:
                current_user.date_of_birth = datetime.strptime(data['date_of_birth'], '%Y-%m-%d').date()
            except ValueError:
                return jsonify({'success': False, 'message': 'Invalid date format'}), 400
        if 'blood_type' in data:
            current_user.blood_type = data['blood_type']
        if 'allergies' in data:
            current_user.allergies = data['allergies']
        if 'current_medications' in data:
            current_user.current_medications = data['current_medications']
        if 'medical_conditions' in data:
            current_user.medical_conditions = data['medical_conditions']
        if 'language' in data:
            current_user.language = data['language']
        if 'notifications_enabled' in data:
            current_user.notifications_enabled = data['notifications_enabled']
        if 'data_sharing' in data:
            current_user.data_sharing = data['data_sharing']
        if 'privacy_level' in data:
            current_user.privacy_level = data['privacy_level']
        
        # Save to database
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Profile updated successfully!',
            'user': {
                'first_name': current_user.first_name,
                'last_name': current_user.last_name,
                'email': current_user.email,
                'phone': current_user.phone,
                'date_of_birth': current_user.date_of_birth.strftime('%Y-%m-%d') if current_user.date_of_birth else None,
                'blood_type': current_user.blood_type,
                'allergies': current_user.allergies,
                'current_medications': current_user.current_medications,
                'medical_conditions': current_user.medical_conditions,
                'language': current_user.language,
                'notifications_enabled': current_user.notifications_enabled,
                'data_sharing': current_user.data_sharing,
                'privacy_level': current_user.privacy_level
            }
        })
        
    except Exception as e:
        db.session.rollback()
        print(f"Error updating profile: {e}")
        return jsonify({'success': False, 'message': f'Error updating profile: {str(e)}'}), 500

@app.route('/patient/change-password', methods=['POST'])
@login_required
def change_password():
    """Change user password"""
    if current_user.role != 'patient':
        return jsonify({'success': False, 'message': 'Access denied'}), 403
    
    try:
        data = request.get_json()
        current_password = data.get('current_password')
        new_password = data.get('new_password')
        
        if not current_password or not new_password:
            return jsonify({'success': False, 'message': 'Missing required fields'}), 400
        
        # Verify current password
        if not current_user.check_password(current_password):
            return jsonify({'success': False, 'message': 'Current password is incorrect'}), 400
        
        # Update password
        current_user.set_password(new_password)
        db.session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Password changed successfully!'
        })
        
    except Exception as e:
        db.session.rollback()
        print(f"Error changing password: {e}")
        return jsonify({'success': False, 'message': f'Error changing password: {str(e)}'}), 500

@app.route('/patient/dashboard')
@login_required
def patient_dashboard():
    """Patient dashboard page"""
    if current_user.role != 'patient':
        flash('Access denied. Patient role required.', 'danger')
        return redirect(url_for('dashboard'))
    
    return render_template('patient/dashboard_topnav.html')

# Load AI training data for enhanced recommendations
try:
    import json
    ai_training_file = 'medical_ai_training_data.xlsx'
    if os.path.exists(ai_training_file):
        ai_data = pd.read_excel(ai_training_file)
        print(f"✅ AI training data loaded: {len(ai_data)} records")
    else:
        print("⚠️ AI training data not found, using rule-based system")
        ai_data = pd.DataFrame()
except Exception as e:
    print(f"Error loading AI training data: {e}")
    ai_data = pd.DataFrame()

@app.route('/patient/ai-recommender', methods=['POST'])
@login_required
def ai_drug_recommender():
    """AI-powered drug recommendation endpoint"""
    if current_user.role != 'patient':
        return jsonify({'success': False, 'message': 'Access denied'}), 403
    
    try:
        symptoms = request.form.get('symptoms', '')
        severity = request.form.get('severity', 'moderate')
        duration = request.form.get('duration', 'few_days')
        
        if not symptoms:
            return jsonify({'success': False, 'message': 'Please provide symptoms'})
        
        # Enhanced AI analysis using comprehensive model
        ai_recommendations = analyze_with_comprehensive_ai(symptoms, severity, duration, ai_data)
        
        if ai_recommendations:
            # Add condition-specific information
            condition_info = ''
            identified_conditions = ai_recommendations.get('conditions', [])
            
            if 'diabetes' in identified_conditions:
                condition_info = 'Diabetes is a chronic condition affecting blood sugar regulation. Regular monitoring of blood glucose levels is essential.'
            elif 'migraine' in identified_conditions:
                condition_info = 'Migraines are neurological headaches often accompanied by nausea, light sensitivity, and visual disturbances.'
            elif 'hypertension' in identified_conditions:
                condition_info = 'High blood pressure requires ongoing management through lifestyle modifications and medication. Regular monitoring is essential for preventing cardiovascular complications.'
            elif 'asthma' in identified_conditions:
                condition_info = 'Asthma is a chronic respiratory condition that requires ongoing management through medication and lifestyle modifications.'
            elif 'arthritis' in identified_conditions:
                condition_info = 'Arthritis causes joint inflammation and pain that can significantly impact daily activities and quality of life.'
            elif 'depression' in identified_conditions:
                condition_info = 'Depression is a serious mental health condition that affects mood, thoughts, and daily functioning.'
            elif 'anxiety' in identified_conditions:
                condition_info = 'Anxiety disorders can significantly impact daily life and may require professional treatment and management.'
            elif 'covid' in identified_conditions:
                condition_info = 'COVID-19 is a viral infection that requires medical attention and monitoring for complications.'
            elif 'flu' in identified_conditions:
                condition_info = 'Influenza is a viral respiratory infection that typically resolves with rest and supportive care.'
            elif 'allergies' in identified_conditions:
                condition_info = 'Allergic reactions occur when the immune system overreacts to normally harmless substances.'
            
            ai_recommendations['condition_info'] = condition_info
            
            return jsonify({
                'success': True,
                'data': ai_recommendations
            })
        else:
            return jsonify({
                'success': False,
                'message': 'Unable to analyze symptoms. Please try again.'
            })
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

# Load comprehensive AI model
try:
    with open('comprehensive_medical_ai_model.pkl', 'rb') as f:
        comprehensive_model = pickle.load(f)
    print("✅ Comprehensive AI model loaded successfully!")
except FileNotFoundError:
    print("⚠️ Comprehensive model not found, using fallback AI")
    comprehensive_model = None
except Exception as e:
    print(f"❌ Error loading comprehensive model: {e}")
    comprehensive_model = None

def analyze_with_comprehensive_ai(symptoms, severity, duration, ai_data):
    """Enhanced AI analysis using comprehensive trained model"""
    global comprehensive_model, drug_df, final_df
    
    if not comprehensive_model:
        # Fallback to original AI if comprehensive model not available
        return analyze_with_ai(symptoms, severity, duration, ai_data)
    
    if drug_df.empty and final_df.empty:
        return None
    
    symptoms_lower = symptoms.lower()
    severity_lower = severity.lower()
    duration_lower = duration.lower()
    
    # Enhanced disease detection with comprehensive model
    detected_diseases = []
    confidence_scores = {}
    detailed_analysis = {}
    
    # Check against comprehensive disease patterns
    for disease_key, pattern in comprehensive_model['disease_patterns'].items():
        keyword_matches = sum(1 for keyword in pattern['keywords'] if keyword in symptoms_lower)
        if keyword_matches > 0:
            base_confidence = pattern['confidence']
            severity_boost = pattern['severity_boost'].get(severity_lower, 0)
            duration_boost = 5 if duration_lower in ['more_than_week', 'week'] else 2 if duration_lower == 'few_days' else 0
            
            final_confidence = min(95, base_confidence + severity_boost + duration_boost + (keyword_matches * 3))
            confidence_scores[disease_key] = final_confidence
            detected_diseases.extend(pattern['conditions'])
            
            # Store detailed analysis for each detected disease
            detailed_analysis[disease_key] = {
                'confidence': final_confidence,
                'keywords_matched': [kw for kw in pattern['keywords'] if kw in symptoms_lower],
                'details': pattern['details'],
                'symptoms_explanation': pattern['symptoms_explanation'],
                'treatment_approach': pattern['treatment_approach'],
                'lifestyle_recommendations': pattern['lifestyle_recommendations'],
                'emergency_signs': pattern['emergency_signs']
            }
    
    # Get enhanced drug recommendations
    recommendations = []
    
    if detected_diseases and not final_df.empty:
        # Sort diseases by confidence and get top 3
        sorted_diseases = sorted(confidence_scores.items(), key=lambda x: x[1], reverse=True)
        top_conditions = [disease for disease, confidence in sorted_diseases[:3]]
        
        for condition in top_conditions:
            # Check final dataset for exact matches
            condition_parts = condition.split()
            for part in condition_parts:
                final_matches = final_df[
                    final_df['disease'].str.contains(part, case=False, na=False)
                ]
                
                if not final_matches.empty:
                    # Get unique drugs from matches
                    unique_drugs = final_matches['drug'].dropna().unique().tolist()
                    
                    for drug in unique_drugs[:5]:  # Top 5 drugs per condition
                        # Get drug details from main dataset if available
                        drug_details = {}
                        if not drug_df.empty:
                            drug_match = drug_df[drug_df['Brand Name'].str.contains(drug, case=False, na=False)]
                            if not drug_match.empty:
                                drug_row = drug_match.iloc[0]
                                drug_details = {
                                    'generic_name': drug_row.get('Generic Name', drug),
                                    'dosage_form': drug_row.get('Dosage Form', 'Tablet'),
                                    'standard_dosage': drug_row.get('Standard Dosage', 'As prescribed'),
                                    'frequency': drug_row.get('Frequency', 'As directed'),
                                    'requires_prescription': drug_row.get('Requires Prescription', 'Yes'),
                                    'side_effects': drug_row.get('Side Effects', 'Consult doctor'),
                                    'interactions': drug_row.get('Interactions', 'Consult doctor'),
                                    'contraindications': drug_row.get('Contraindications', 'Consult doctor')
                                }
                        
                        recommendation = {
                            'brand_name': drug,
                            'condition': condition,
                            'confidence': confidence_scores[condition],
                            'source': 'clinical_dataset',
                            'disease_confidence': confidence_scores[condition],
                            **drug_details
                        }
                        recommendations.append(recommendation)
    
    # If no recommendations from final dataset, try main dataset
    if not recommendations and not drug_df.empty:
        # Use keywords to find relevant drugs
        for disease_key, confidence in sorted_diseases[:2]:
            pattern = comprehensive_model['disease_patterns'][disease_key]
            for keyword in pattern['keywords'][:3]:  # Top 3 keywords
                drug_matches = drug_df[
                    drug_df['Primary Condition'].str.contains(keyword, case=False, na=False)
                ]
                
                if not drug_matches.empty:
                    for _, drug_row in drug_matches.head(3).iterrows():
                        recommendation = {
                            'brand_name': drug_row['Brand Name'],
                            'generic_name': drug_row['Generic Name'],
                            'primary_condition': drug_row['Primary Condition'],
                            'dosage_form': drug_row['Dosage Form'],
                            'standard_dosage': drug_row['Standard Dosage'],
                            'frequency': drug_row['Frequency'],
                            'requires_prescription': drug_row['Requires Prescription'],
                            'side_effects': drug_row['Side Effects'],
                            'interactions': drug_row['Interactions'],
                            'contraindications': drug_row['Contraindications'],
                            'condition': disease_key,
                            'confidence': confidence,
                            'source': 'main_dataset',
                            'disease_confidence': confidence
                        }
                        recommendations.append(recommendation)
    
    # Remove duplicates and sort by confidence
    unique_recommendations = []
    seen_drugs = set()
    for rec in recommendations:
        if rec['brand_name'] not in seen_drugs:
            unique_recommendations.append(rec)
            seen_drugs.add(rec['brand_name'])
    
    # Sort by disease confidence
    unique_recommendations.sort(key=lambda x: x['disease_confidence'], reverse=True)
    
    # Generate comprehensive condition information
    condition_info = ''
    if detected_diseases:
        top_disease = max(confidence_scores, key=confidence_scores.get)
        if top_disease in detailed_analysis:
            analysis = detailed_analysis[top_disease]
            
            condition_info = f"""
            <div class="condition-analysis">
                <h6><strong>Detected Condition:</strong> {', '.join(comprehensive_model['disease_patterns'][top_disease]['conditions'])}</h6>
                <p><strong>Confidence:</strong> {confidence_scores[top_disease]}%</p>
                <p><strong>Details:</strong> {analysis['details']}</p>
                <p><strong>Common Symptoms:</strong> {analysis['symptoms_explanation']}</p>
                <p><strong>Treatment Approach:</strong> {analysis['treatment_approach']}</p>
                <p><strong>Lifestyle Recommendations:</strong> {analysis['lifestyle_recommendations']}</p>
                <div class="emergency-warning">
                    <strong>⚠️ Emergency Signs:</strong> {analysis['emergency_signs']}
                </div>
            </div>
            """
    
    # Add disclaimer and follow-up recommendations
    disclaimer = comprehensive_model['response_templates']['disclaimer']
    follow_up = comprehensive_model['response_templates']['follow_up']
    
    return {
        'conditions': list(set(detected_diseases)),
        'recommendations': unique_recommendations[:8],  # Top 8 recommendations
        'confidence': max(confidence_scores.values()) if confidence_scores else 0,
        'condition_info': condition_info,
        'detected_diseases_confidence': confidence_scores,
        'detailed_analysis': detailed_analysis,
        'model_type': 'enhanced_comprehensive_v2',
        'training_data_size': len(comprehensive_model.get('training_data', [])),
        'disclaimer': disclaimer,
        'follow_up': follow_up,
        'keywords_matched': {
            disease: [kw for kw in comprehensive_model['disease_patterns'][d]['keywords'] if kw in symptoms_lower]
            for d in detected_diseases if d in comprehensive_model['disease_patterns']
        }
    }

# Keep original function as fallback
def analyze_with_ai(symptoms, severity, duration, ai_data):
    """Original AI analysis function as fallback"""
    global drug_df, final_df
    
    if drug_df.empty and final_df.empty:
        return None
    
    # Simple keyword-based analysis as fallback
    symptoms_lower = symptoms.lower()
    recommendations = []
    
    # Use main dataset for fallback
    if not drug_df.empty:
        # Simple keyword matching
        for _, drug_row in drug_df.head(20).iterrows():
            condition = drug_row.get('Primary Condition', '').lower()
            if condition and any(word in symptoms_lower for word in condition.split()[:2]):
                recommendations.append({
                    'brand_name': drug_row['Brand Name'],
                    'generic_name': drug_row['Generic Name'],
                    'primary_condition': drug_row['Primary Condition'],
                    'dosage_form': drug_row['Dosage Form'],
                    'standard_dosage': drug_row['Standard Dosage'],
                    'frequency': drug_row['Frequency'],
                    'requires_prescription': drug_row['Requires Prescription'],
                    'condition': condition,
                    'confidence': 60,
                    'source': 'main_dataset'
                })
    
    return {
        'conditions': ['Unknown'],
        'recommendations': recommendations[:5],
        'confidence': 60,
        'condition_info': 'Unable to determine specific condition. Please consult with a healthcare professional for proper diagnosis.',
        'model_type': 'fallback'
    }

# Load comprehensive AI model
try:
    with open('comprehensive_medical_ai_model.pkl', 'rb') as f:
        comprehensive_model = pickle.load(f)
    print("✅ Enhanced Comprehensive AI model v2.0 loaded successfully!")
except FileNotFoundError:
    print("⚠️ Enhanced comprehensive model not found, using fallback AI")
    comprehensive_model = None
except Exception as e:
    print(f"❌ Error loading comprehensive model: {e}")
    comprehensive_model = None

# API endpoint for diseases
# API endpoint for diseases
@app.route('/api/diseases')
def api_diseases():
    """Get list of all diseases/conditions from final.csv dataset"""
    try:
        global final_df
        if final_df.empty:
            return jsonify({'success': False, 'message': 'No disease data available'})
        
        # Use the correct column name from final.csv
        condition_column = 'disease'
        
        if condition_column not in final_df.columns:
            return jsonify({
                'success': False,
                'message': f'Column {condition_column} not found in final.csv dataset'
            })
        
        # Get unique conditions and filter out empty/null values
        conditions = final_df[condition_column].dropna().unique().tolist()
        conditions = [cond for cond in conditions if cond and str(cond).strip() != '']
        conditions = sorted(list(set(conditions)))  # Remove duplicates and sort
        
        return jsonify({
            'success': True,
            'conditions': conditions,
            'count': len(conditions),
            'total_drugs': len(final_df)
        })
        
    except Exception as e:
        print(f"Error loading diseases: {e}")
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/drugs/<condition>')
def api_drugs_by_condition(condition):
    """Get drugs for a specific condition from final.csv dataset"""
    try:
        global final_df
        if final_df.empty:
            return jsonify({'success': False, 'message': 'No drug data available'})
        
        # Find drugs for the condition
        condition_drugs = final_df[final_df['disease'].str.contains(condition, case=False, na=False)]
        
        if condition_drugs.empty:
            return jsonify({
                'success': False,
                'message': f'No drugs found for condition: {condition}'
            })
        
        # Get unique drugs
        unique_drugs = condition_drugs['drug'].dropna().unique().tolist()
        unique_drugs = [drug for drug in unique_drugs if drug and str(drug).strip() != '']
        unique_drugs = sorted(list(set(unique_drugs)))
        
        return jsonify({
            'success': True,
            'condition': condition,
            'drugs': unique_drugs,
            'count': len(unique_drugs)
        })
        
    except Exception as e:
        print(f"Error loading drugs for condition {condition}: {e}")
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/all-drugs')
def api_all_drugs():
    """Get all drugs from main dataset"""
    try:
        global drug_df
        if drug_df.empty:
            return jsonify({'success': False, 'message': 'No drug data available'})
        
        drugs = []
        for _, drug_row in drug_df.iterrows():
            drug_info = {
                'brand_name': drug_row.get('Brand Name', ''),
                'generic_name': drug_row.get('Generic Name', ''),
                'primary_condition': drug_row.get('Primary Condition', ''),
                'dosage_form': drug_row.get('Dosage Form', ''),
                'standard_dosage': drug_row.get('Standard Dosage', ''),
                'frequency': drug_row.get('Frequency', ''),
                'requires_prescription': drug_row.get('Requires Prescription', 'Yes'),
                'side_effects': drug_row.get('Side Effects', ''),
                'interactions': drug_row.get('Interactions', ''),
                'contraindications': drug_row.get('Contraindications', '')
            }
            drugs.append(drug_info)
        
        return jsonify({
            'success': True,
            'drugs': drugs,
            'count': len(drugs)
        })
        
    except Exception as e:
        print(f"Error loading all drugs: {e}")
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/all-combined-drugs')
def api_all_combined_drugs():
    """Get all drugs from both datasets"""
    try:
        global drug_df, final_df
        
        all_drugs = []
        main_count = 0
        final_count = 0
        
        # Add drugs from main dataset
        if not drug_df.empty:
            for _, drug_row in drug_df.iterrows():
                drug_info = {
                    'brand_name': drug_row.get('Brand Name', ''),
                    'generic_name': drug_row.get('Generic Name', ''),
                    'primary_condition': drug_row.get('Primary Condition', ''),
                    'dosage_form': drug_row.get('Dosage Form', ''),
                    'standard_dosage': drug_row.get('Standard Dosage', ''),
                    'frequency': drug_row.get('Frequency', ''),
                    'requires_prescription': drug_row.get('Requires Prescription', 'Yes'),
                    'side_effects': drug_row.get('Side Effects', ''),
                    'interactions': drug_row.get('Interactions', ''),
                    'contraindications': drug_row.get('Contraindications', ''),
                    'source': 'main_dataset'
                }
                all_drugs.append(drug_info)
                main_count += 1
        
        # Add drugs from final dataset
        if not final_df.empty:
            for _, final_row in final_df.iterrows():
                drug_info = {
                    'brand_name': final_row.get('drug', ''),
                    'generic_name': final_row.get('drug', ''),
                    'primary_condition': final_row.get('disease', ''),
                    'dosage_form': 'Not specified',
                    'standard_dosage': 'As prescribed',
                    'frequency': 'As directed',
                    'requires_prescription': 'Varies',
                    'side_effects': 'Consult doctor',
                    'interactions': 'Consult doctor',
                    'contraindications': 'Consult doctor',
                    'source': 'final_csv'
                }
                all_drugs.append(drug_info)
                final_count += 1
        
        return jsonify({
            'success': True,
            'drugs': all_drugs,
            'count': len(all_drugs),
            'main_dataset_count': main_count,
            'final_csv_count': final_count
        })
        
    except Exception as e:
        print(f"Error loading combined drugs: {e}")
        return jsonify({'success': False, 'message': str(e)})

@app.route('/api/drug-interactions', methods=['POST'])
def api_drug_interactions():
    """Check for drug interactions"""
    try:
        data = request.get_json()
        drugs = data.get('drugs', [])
        
        if len(drugs) < 2:
            return jsonify({
                'success': False,
                'message': 'Please provide at least 2 drugs to check interactions'
            })
        
        # Simple interaction checking (in a real system, this would use a comprehensive database)
        interactions = []
        
        # Check for common interactions
        interaction_pairs = {
            ('warfarin', 'aspirin'): 'Increased risk of bleeding',
            ('lisinopril', 'potassium supplements'): 'Hyperkalemia risk',
            ('metformin', 'iodinated contrast'): 'Lactic acidosis risk',
            ('statins', 'grapefruit'): 'Increased statin levels',
            ('ssri', 'maoi'): 'Serotonin syndrome risk'
        }
        
        for i, drug1 in enumerate(drugs):
            for drug2 in drugs[i+1:]:
                drug1_lower = drug1.lower()
                drug2_lower = drug2.lower()
                
                for (med1, med2), interaction in interaction_pairs.items():
                    if (med1 in drug1_lower and med2 in drug2_lower) or \
                       (med1 in drug2_lower and med2 in drug1_lower):
                        interactions.append({
                            'drug1': drug1,
                            'drug2': drug2,
                            'interaction': interaction,
                            'severity': 'moderate'
                        })
        
        return jsonify({
            'success': True,
            'interactions': interactions,
            'checked_drugs': drugs,
            'message': f'Checked {len(drugs)} drugs for interactions'
        })
        
    except Exception as e:
        print(f"Error checking drug interactions: {e}")
        return jsonify({'success': False, 'message': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
