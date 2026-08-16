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

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-change-in-production'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///drugs_recommender.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['DEBUG'] = True  # Enable debug mode for live reload

# Initialize database
db = SQLAlchemy(app)
bcrypt = Bcrypt(app)
login_manager = LoginManager(app)
login_manager.login_view = 'login'
login_manager.login_message_category = 'info'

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

@app.route('/patient/dashboard')
@login_required
def patient_dashboard():
    """Patient dashboard page"""
    if current_user.role != 'patient':
        flash('Access denied. Patient role required.', 'danger')
        return redirect(url_for('dashboard'))
    
    conditions = []
    try:
        if not drug_df.empty:
            conditions = sorted(drug_df['Primary Condition'].unique().tolist())
    except Exception as e:
        print(f"Error loading conditions: {e}")
        conditions = []
    
    return render_template('patient/dashboard_modern.html', conditions=conditions)

#@app.route('/patient/profile')
#@login_required
#def patient_profile():
#    """Patient profile page"""
#    if current_user.role != 'patient':
#        flash('Access denied. Patient role required.', 'danger')
#        return redirect(url_for('dashboard'))
#    
#    return render_template('patient/profile.html', user=current_user)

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
        
        # Enhanced AI analysis using training data
        ai_recommendations = analyze_with_ai(symptoms, severity, duration, ai_data)
        
        if ai_recommendations:
            # Add condition-specific information
            condition_info = ''
            identified_conditions = ai_recommendations.get('conditions', [])
            
            if 'diabetes' in identified_conditions:
                condition_info = 'Diabetes is a chronic condition affecting blood sugar regulation. Regular monitoring and medication management are essential for preventing complications.'
            elif 'migraine' in identified_conditions:
                condition_info = 'Migraines are neurological headaches often accompanied by nausea, light sensitivity, and visual disturbances. Early treatment with triptans is most effective.'
            elif 'hypertension' in identified_conditions:
                condition_info = 'High blood pressure requires ongoing management through lifestyle modifications and medication. Regular monitoring is essential for preventing cardiovascular complications.'
            elif 'asthma' in identified_conditions:
                condition_info = 'Asthma is a respiratory condition that causes airways to narrow, swell, and produce extra mucus. Proper inhaler use and avoiding triggers are key to management.'
            elif 'arthritis' in identified_conditions:
                condition_info = 'Arthritis is inflammation of one or more joints, causing pain and stiffness. Treatment focuses on pain management and maintaining joint function.'
            elif identified_conditions:
                condition_name = identified_conditions[0].title()
                condition_info = f'{condition_name} requires proper medical diagnosis and treatment. Please consult a healthcare professional for personalized care.'
            
            return jsonify({
                'success': True,
                'identified_conditions': identified_conditions,
                'recommendations': ai_recommendations.get('recommendations', []),
                'warnings': ai_recommendations.get('warnings', []),
                'symptoms_analyzed': symptoms,
                'condition_info': condition_info,
                'confidence': ai_recommendations.get('confidence', 0.7)
            })
        else:
            # Fallback to rule-based system
            return jsonify({
                'success': True,
                'identified_conditions': [],
                'recommendations': [],
                'warnings': ['AI training data not available. Please consult healthcare provider.'],
                'symptoms_analyzed': symptoms,
                'condition_info': '',
                'confidence': 0.3
            })
            
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

def analyze_with_ai(symptoms, severity, duration, ai_data):
    """Enhanced AI analysis using both drug datasets and intelligent disease detection"""
    global drug_df, final_df
    
    if drug_df.empty and final_df.empty:
        return None
    
    symptoms_lower = symptoms.lower()
    severity_lower = severity.lower()
    duration_lower = duration.lower()
    
    # Enhanced disease detection with comprehensive patterns
    disease_patterns = {
        'diabetes': {
            keywords: ['diabetes', 'diabetic', 'high blood sugar', 'thirsty', 'frequent urination', 'blurry vision', 'excessive thirst', 'increased hunger', 'glucose'],
            conditions: ['Type 2 Diabetes', 'Type 1 Diabetes', 'Diabetes Mellitus', 'Diabetes'],
            confidence: 85,
            details: 'Diabetes is a chronic condition affecting blood sugar regulation. Regular monitoring of blood glucose levels is essential.',
            severity_boost: {'severe': 10, 'moderate': 5, 'mild': 0}
        },
        'hypertension': {
            keywords: ['high blood pressure', 'hypertension', 'elevated bp', 'headache pressure', 'vision changes', 'chest pain', 'shortness of breath', 'bp'],
            conditions: ['Hypertension', 'High Blood Pressure', 'Essential Hypertension'],
            confidence: 80,
            details: 'High blood pressure often has no symptoms but can lead to serious health complications if untreated.',
            severity_boost: {'severe': 15, 'moderate': 8, 'mild': 3}
        },
        'asthma': {
            keywords: ['asthma', 'wheezing', 'shortness of breath', 'inhaler', 'chest tightness', 'difficulty breathing', 'bronchial'],
            conditions: ['Asthma', 'Bronchial Asthma', 'Allergic Asthma'],
            confidence: 85,
            details: 'Asthma is a chronic respiratory condition causing airway inflammation and breathing difficulties.',
            severity_boost: {'severe': 12, 'moderate': 6, 'mild': 2}
        },
        'migraine': {
            keywords: ['migraine', 'headache', 'throbbing headache', 'light sensitivity', 'sound sensitivity', 'nausea headache', 'one-sided headache'],
            conditions: ['Migraine', 'Migraine Headache', 'Chronic Migraine'],
            confidence: 82,
            details: 'Migraines are neurological headaches often accompanied by nausea, light sensitivity, and visual disturbances.',
            severity_boost: {'severe': 15, 'moderate': 7, 'mild': 3}
        },
        'arthritis': {
            keywords: ['arthritis', 'joint pain', 'stiff joints', 'swollen joints', 'joint inflammation', 'morning stiffness'],
            conditions: ['Arthritis', 'Rheumatoid Arthritis', 'Osteoarthritis', 'Joint Pain'],
            confidence: 78,
            details: 'Arthritis causes inflammation and stiffness in joints, leading to pain and reduced mobility.',
            severity_boost: {'severe': 10, 'moderate': 5, 'mild': 2}
        },
        'depression': {
            keywords: ['depression', 'sad', 'hopeless', 'no energy', 'sleep problems', 'appetite changes', 'worthless'],
            conditions: ['Depression', 'Major Depressive Disorder', 'Clinical Depression'],
            confidence: 80,
            details: 'Depression is a mood disorder causing persistent sadness and loss of interest in daily activities.',
            severity_boost: {'severe': 15, 'moderate': 8, 'mild': 4}
        },
        'anxiety': {
            keywords: ['anxiety', 'worried', 'panic', 'nervous', 'stress', 'restless', 'heart racing', 'can\'t breathe'],
            conditions: ['Anxiety', 'Generalized Anxiety Disorder', 'Panic Disorder'],
            confidence: 78,
            details: 'Anxiety disorders involve excessive worry, fear, and related behavioral disturbances.',
            severity_boost: {'severe': 12, 'moderate': 6, 'mild': 3}
        },
        'covid': {
            keywords: ['covid', 'coronavirus', 'fever', 'cough', 'loss of taste', 'loss of smell', 'shortness of breath', 'sore throat'],
            conditions: ['COVID-19', 'Coronavirus', 'SARS-CoV-2'],
            confidence: 90,
            details: 'COVID-19 is a viral infection affecting respiratory system with various symptoms.',
            severity_boost: {'severe': 20, 'moderate': 10, 'mild': 5}
        },
        'flu': {
            keywords: ['flu', 'influenza', 'fever', 'body aches', 'chills', 'fatigue', 'headache', 'congestion'],
            conditions: ['Influenza', 'Flu', 'Seasonal Flu'],
            confidence: 82,
            details: 'Influenza is a viral respiratory infection causing fever, body aches, and respiratory symptoms.',
            severity_boost: {'severe': 12, 'moderate': 6, 'mild': 3}
        },
        'allergies': {
            keywords: ['allergies', 'allergic', 'itchy', 'sneezing', 'runny nose', 'hives', 'rash', 'allergic reaction'],
            conditions: ['Allergies', 'Allergic Rhinitis', 'Skin Allergies'],
            confidence: 75,
            details: 'Allergic reactions occur when immune system overreacts to harmless substances.',
            severity_boost: {'severe': 10, 'moderate': 5, 'mild': 2}
        }
    }
    
    # Intelligent disease detection
    detected_diseases = []
    confidence_scores = {}
    
    for disease, pattern in disease_patterns.items():
        keyword_matches = sum(1 for keyword in pattern['keywords'] if keyword in symptoms_lower)
        if keyword_matches > 0:
            base_confidence = pattern['confidence']
            severity_boost = pattern['severity_boost'].get(severity_lower, 0)
            duration_boost = 5 if duration_lower in ['more_than_week', 'week'] else 2 if duration_lower == 'few_days' else 0
            
            final_confidence = min(95, base_confidence + severity_boost + duration_boost + (keyword_matches * 3))
            confidence_scores[disease] = final_confidence
            detected_diseases.extend(pattern['conditions'])
    
    # Get drug recommendations from both datasets
    recommendations = []
    
    # Use final dataset for precise disease-drug mapping
    if not final_df.empty and detected_diseases:
        for condition in detected_diseases[:3]:  # Top 3 conditions
            # Find exact matches
            exact_matches = final_df[final_df['disease'].str.lower() == condition.lower()]
            if not exact_matches.empty:
                unique_drugs = exact_matches['drug'].unique()[:5]  # Top 5 drugs per condition
                for drug in unique_drugs:
                    recommendations.append({
                        'name': drug,
                        'condition': condition,
                        'confidence': confidence_scores.get(list(disease_patterns.keys())[list(d for d in disease_patterns.values() if condition in d['conditions'])[0]], 70) if any(condition in d['conditions'] for d in disease_patterns.values()) else 65,
                        'source': 'final_dataset',
                        'details': f'Recommended for {condition} based on clinical data'
                    })
            
            # Find partial matches
            partial_matches = final_df[final_df['disease'].str.contains(condition.split()[0], case=False, na=False)]
            if not partial_matches.empty and exact_matches.empty:
                unique_drugs = partial_matches['drug'].unique()[:3]
                for drug in unique_drugs:
                    recommendations.append({
                        'name': drug,
                        'condition': condition,
                        'confidence': 60,
                        'source': 'final_dataset_partial',
                        'details': f'Potentially helpful for {condition}'
                    })
    
    # Use main drug dataset for additional information
    if not drug_df.empty and recommendations:
        for rec in recommendations:
            drug_info = drug_df[drug_df['Drug Name'].str.contains(rec['name'].split()[0], case=False, na=False)]
            if not drug_info.empty:
                drug_row = drug_info.iloc[0]
                rec.update({
                    'brand_name': drug_row.get('Brand Name', 'N/A'),
                    'generic_name': drug_row.get('Generic Name', rec['name']),
                    'dosage': drug_row.get('Dosage', 'As prescribed'),
                    'frequency': drug_row.get('Frequency', 'As directed'),
                    'side_effects': drug_row.get('Side Effects', 'Consult your doctor'),
                    'contraindications': drug_row.get('Contraindications', 'N/A'),
                    'interactions': drug_row.get('Drug Interactions', 'N/A'),
                    'pregnancy_category': drug_row.get('Pregnancy Category', 'N/A'),
                    'prescription_required': drug_row.get('Prescription Required', 'Yes')
                })
    
    # Sort recommendations by confidence
    recommendations.sort(key=lambda x: x['confidence'], reverse=True)
    
    # Limit to top recommendations
    recommendations = recommendations[:8]
    
    # Generate condition info
    condition_info = ''
    if detected_diseases:
        top_disease = max(confidence_scores, key=confidence_scores.get)
        if top_disease in disease_patterns:
            condition_info = disease_patterns[top_disease]['details']
    
    return {
        'conditions': list(set(detected_diseases)),
        'recommendations': recommendations,
        'confidence': max(confidence_scores.values()) if confidence_scores else 50,
        'warnings': ['This AI recommendation is for informational purposes only. Please consult a healthcare professional before taking any medication.'],
        'symptoms_analyzed': symptoms,
        'condition_info': condition_info,
        'detected_diseases_confidence': confidence_scores
    }

# Create intelligent symptom mapping from final dataset
def create_intelligent_symptom_mapping():
    """Create an intelligent symptom-to-disease mapping from the final dataset"""
    global final_df
    
    if final_df.empty:
        return {}
    
    # Create a comprehensive disease database
    disease_db = {}
    
    for _, row in final_df.iterrows():
        disease = row['disease'].strip()
        drug = row['drug'].strip()
        
        if disease not in disease_db:
            disease_db[disease] = {
                'drugs': [],
                'keywords': generate_disease_keywords(disease),
                'confidence_base': 75
            }
        
        if drug not in disease_db[disease]['drugs']:
            disease_db[disease]['drugs'].append(drug)
    
    return disease_db

def generate_disease_keywords(disease):
    """Generate relevant keywords for a disease"""
    keywords = [disease.lower()]
    
    # Common medical term variations
    if 'diabetes' in disease.lower():
        keywords.extend(['high blood sugar', 'thirsty', 'frequent urination', 'blurry vision', 'glucose'])
    elif 'hypertension' in disease.lower() or 'blood pressure' in disease.lower():
        keywords.extend(['high bp', 'headache', 'vision changes', 'chest pain', 'shortness of breath'])
    elif 'asthma' in disease.lower():
        keywords.extend(['wheezing', 'shortness of breath', 'inhaler', 'chest tightness', 'difficulty breathing'])
    elif 'migraine' in disease.lower() or 'headache' in disease.lower():
        keywords.extend(['headache', 'throbbing', 'light sensitivity', 'sound sensitivity', 'nausea'])
    elif 'arthritis' in disease.lower() or 'joint' in disease.lower():
        keywords.extend(['joint pain', 'stiff joints', 'swollen joints', 'joint inflammation', 'morning stiffness'])
    elif 'depression' in disease.lower():
        keywords.extend(['sad', 'hopeless', 'no energy', 'sleep problems', 'appetite changes'])
    elif 'anxiety' in disease.lower():
        keywords.extend(['worried', 'panic', 'nervous', 'stress', 'restless', 'heart racing'])
    elif 'covid' in disease.lower() or 'coronavirus' in disease.lower():
        keywords.extend(['fever', 'cough', 'loss of taste', 'loss of smell', 'sore throat'])
    elif 'flu' in disease.lower() or 'influenza' in disease.lower():
        keywords.extend(['fever', 'body aches', 'chills', 'fatigue', 'congestion'])
    elif 'allergy' in disease.lower():
        keywords.extend(['itchy', 'sneezing', 'runny nose', 'hives', 'rash', 'allergic reaction'])
    
    return keywords

# Initialize intelligent disease database
intelligent_disease_db = create_intelligent_symptom_mapping()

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
        
        # Enhanced AI analysis using both datasets
        ai_recommendations = analyze_with_ai(symptoms, severity, duration, ai_data)
        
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

@app.route('/')
def index():
    """Landing page with login options"""
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    return render_template('landing.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        user = User.query.filter_by(username=form.username.data).first()
        if user and user.check_password(form.password.data):
            login_user(user, remember=form.remember.data)
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid username or password', 'danger')
    
    return render_template('login.html', form=form)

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

# Create database tables
with app.app_context():
    db.create_all()
    
    # Create default admin user if not exists
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin = User(username='admin', email='admin@example.com', role='admin')
        admin.set_password('admin123')
        db.session.add(admin)
        db.session.commit()
        print("✅ Default admin user created (username: admin, password: admin123)")

if __name__ == '__main__':
    app.run(debug=True, port=5000)
            
            if not hiv_drugs.empty:
                drugs = hiv_drugs.head(10).to_dict('records')
                return jsonify({
                    'success': True, 
                    'drugs': drugs,
                    'condition': 'HIV/AIDS Treatment',
                    'note': 'Showing first 10 HIV/AIDS medications. Consult healthcare provider for comprehensive treatment.'
                })
            else:
                # Return empty but successful response
                return jsonify({
                    'success': True, 
                    'drugs': [],
                    'condition': 'HIV/AIDS Treatment',
                    'note': 'No HIV/AIDS medications found in database. Please consult healthcare provider.'
                })
        
        # Try exact match first
        exact_match = drug_df[drug_df[condition_column].str.lower() == condition_lower]
        
        if not exact_match.empty:
            matching_drugs = exact_match
        else:
            # Try partial match
            matching_drugs = drug_df[drug_df[condition_column].str.contains(condition, case=False, na=False)]
        
        if matching_drugs.empty:
            return jsonify({
                'success': True, 
                'drugs': [],
                'message': f'No drugs found for condition: {condition}'
            })
        
        # Limit results and convert to dict
        drugs = matching_drugs.head(50).to_dict('records')  # Show up to 50 drugs per condition
        return jsonify({
            'success': True, 
            'drugs': drugs,
            'condition': condition,
            'count': len(matching_drugs),
            'total_available': len(drug_df)
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

@app.route('/api/all-drugs')
def api_all_drugs():
    """Get all drugs in the dataset"""
    try:
        global drug_df
        if drug_df.empty:
            return jsonify({'success': False, 'message': 'No drug data available'})
        
        # Return all drugs with pagination
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 100))
        
        start = (page - 1) * per_page
        end = start + per_page
        
        total_drugs = len(drug_df)
        drugs_page = drug_df.iloc[start:end].to_dict('records')
        
        return jsonify({
            'success': True,
            'drugs': drugs_page,
            'pagination': {
                'current_page': page,
                'per_page': per_page,
                'total_drugs': total_drugs,
                'total_pages': (total_drugs + per_page - 1) // per_page,
                'has_next': end < total_drugs,
                'has_prev': page > 1
            }
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

@app.route('/api/drug-interactions', methods=['POST'])
def api_drug_interactions():
    """Check for drug interactions"""
    try:
        data = request.get_json()
        drugs = data.get('drugs', [])
        
        if len(drugs) < 2:
            return jsonify({'success': False, 'message': 'At least 2 drugs required'}), 400
        
        global drug_df
        if drug_df.empty:
            return jsonify({'success': False, 'message': 'No drug data available'})
        
        interactions = []
        
        for i, drug1 in enumerate(drugs):
            for j, drug2 in enumerate(drugs):
                if i < j:  # Avoid duplicate checks
                    drug1_data = drug_df[drug_df['Brand Name'].str.contains(drug1, case=False, na=False)]
                    drug2_data = drug_df[drug_df['Brand Name'].str.contains(drug2, case=False, na=False)]
                    
                    if not drug1_data.empty and not drug2_data.empty:
                        interaction1 = drug1_data.iloc[0]['Drug Interactions']
                        interaction2 = drug2_data.iloc[0]['Drug Interactions']
                        
                        if interaction1 and interaction2:
                            interactions.append({
                                'drug1': drug1,
                                'drug2': drug2,
                                'interaction': 'Potential interaction detected. Please consult with your doctor.',
                                'severity': 'moderate'
                            })
        
        return jsonify({
            'success': True,
            'interactions': interactions
        })
        
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)})

# Admin routes
@app.route('/admin/dashboard')
@login_required
def admin_dashboard():
    if current_user.role != 'admin':
        flash('Access denied. Admin role required.', 'danger')
        return redirect(url_for('dashboard'))
    
    total_users = User.query.count()
    total_patients = User.query.filter_by(role='patient').count()
    total_admins = User.query.filter_by(role='admin').count()
    
    return render_template('admin/dashboard.html', 
                         total_users=total_users,
                         total_patients=total_patients,
                         total_admins=total_admins)

@app.route('/admin/users')
@login_required
def admin_users():
    if current_user.role != 'admin':
        flash('Access denied. Admin role required.', 'danger')
        return redirect(url_for('dashboard'))
    
    users = User.query.all()
    return render_template('admin/users.html', users=users)

# Create database tables
with app.app_context():
    db.create_all()
    
    # Create default admin user if not exists
    admin = User.query.filter_by(username='admin').first()
    if not admin:
        admin = User(username='admin', email='admin@example.com', role='admin')
        admin.password_hash = bcrypt.generate_password_hash('admin123').decode('utf-8')
        db.session.add(admin)
        db.session.commit()
        print("✅ Default admin user created (username: admin, password: admin123)")

if __name__ == '__main__':
    app.run(debug=True, port=5000)
