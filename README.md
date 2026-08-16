# Drugs Recommender System - MediRec

A comprehensive drug recommendation system built with Python Flask, featuring user authentication, role-based access control, and a modern UI design.

## Features

### 🔐 Authentication System
- User registration and login
- Role-based access (Admin/Patient)
- Secure password hashing with bcrypt
- Session management

### 👨‍💼 Admin Dashboard
- User management
- System statistics
- Real-time user monitoring
- Quick actions panel

### 👩‍⚕️ Patient Interface
- Drug search by name, condition, or category
- Detailed drug information
- Related drug recommendations
- Health tips and educational content

### 📊 Drug Database
- 10,000+ drugs from Excel dataset
- Comprehensive drug information (dosage, side effects, interactions)
- Condition-based recommendations
- Category filtering

### 🎨 Modern UI/UX
- Responsive design with Bootstrap 5
- Drug loading animations
- Interactive components
- Professional healthcare theme
- Mobile-friendly interface

## Technology Stack

### Backend
- **Python 3.7+**
- **Flask** - Web framework
- **Flask-SQLAlchemy** - ORM
- **Flask-Login** - Authentication
- **Flask-WTF** - Form handling
- **Flask-Bcrypt** - Password hashing
- **Pandas** - Data processing
- **SQLite** - Database

### Frontend
- **HTML5/CSS3/JavaScript**
- **Bootstrap 5** - UI framework
- **Font Awesome** - Icons
- **Custom animations** - Drug loading effects

## Installation

### Prerequisites
- Python 3.7 or higher
- pip package manager

### Setup Instructions

1. **Clone or download the project**
   ```bash
   # If you have the project folder, navigate to it
   cd drugs
   ```

2. **Install required packages**
   ```bash
   pip install -r requirements.txt
   ```

3. **Ensure the Excel dataset is present**
   - Make sure `Drug_Recommendations_Dataset (1).xlsx` is in the project root
   - The system will automatically load this data on first run

4. **Run the application**
   ```bash
   python app.py
   ```

5. **Access the application**
   - Open your web browser
   - Go to `http://localhost:5000`
   - Register as a new user (admin or patient)

## Usage

### For Admin Users
1. Register as an admin user
2. Login to access the admin dashboard
3. Manage users, view statistics, and monitor system health

### For Patients
1. Register as a patient user
2. Login to access the patient dashboard
3. Search for drugs by name, condition, or category
4. View detailed drug information and recommendations

### Default Features
- **Quick Search**: Find drugs instantly
- **Condition Filtering**: Browse by medical conditions
- **Detailed Information**: Complete drug profiles with dosage, side effects, and interactions
- **Related Drugs**: Discover alternative medications
- **Health Tips**: Educational content for patients

## Project Structure

```
drugs/
├── app.py                      # Main Flask application
├── requirements.txt            # Python dependencies
├── Drug_Recommendations_Dataset (1).xlsx  # Drug database
├── templates/                  # HTML templates
│   ├── base.html             # Base template
│   ├── login.html            # Login page
│   ├── register.html         # Registration page
│   ├── admin/                # Admin templates
│   │   ├── dashboard.html    # Admin dashboard
│   │   └── users.html        # User management
│   └── patient/              # Patient templates
│       ├── dashboard.html    # Patient dashboard
│       ├── search.html       # Drug search
│       └── drug_detail.html  # Drug details
├── static/                    # Static files
│   ├── css/
│   │   └── style.css         # Custom styles
│   ├── js/
│   │   └── main.js          # JavaScript functionality
│   └── images/               # Image assets
└── drugs_recommender.db      # SQLite database (auto-created)
```

## Database Schema

### Users Table
- id, username, email, password_hash
- role (admin/patient), profile information
- created_at timestamp

### Drugs Table
- drug_id, brand_name, generic_name
- drug_category, primary_condition
- dosage information, side effects
- manufacturer, approval status
- And 15+ more fields from the Excel dataset

## Security Features

- Password hashing with bcrypt
- Session-based authentication
- Role-based access control
- Input validation and sanitization
- XSS protection
- CSRF protection with Flask-WTF

## API Endpoints

### Authentication
- `POST /register` - User registration
- `POST /login` - User login
- `GET /logout` - User logout

### Admin Routes
- `GET /admin/dashboard` - Admin dashboard
- `GET /admin/users` - User management
- `GET /admin/stats` - System statistics

### Patient Routes
- `GET /patient/dashboard` - Patient dashboard
- `GET /patient/search` - Drug search
- `GET /patient/drug/<id>` - Drug details

### API Routes
- `GET /api/conditions` - List all conditions
- `GET /api/drugs/search` - Search drugs API

## Customization

### Adding New Features
1. Modify `app.py` for backend logic
2. Add new templates in the `templates/` folder
3. Update styles in `static/css/style.css`
4. Add JavaScript functionality in `static/js/main.js`

### Database Modifications
1. Update models in `app.py`
2. Run the application to auto-migrate (for development)
3. For production, use Flask-Migrate for proper migrations

### UI Customization
- Modify Bootstrap variables in `static/css/style.css`
- Add new animations and transitions
- Update color schemes and themes

## Deployment

### For Development
```bash
python app.py
```

### For Production
Consider using:
- Gunicorn as WSGI server
- Nginx as reverse proxy
- PostgreSQL/MySQL for production database
- Environment variables for configuration

## Troubleshooting

### Common Issues

1. **Database not loading**
   - Ensure Excel file is in the correct location
   - Check file permissions

2. **Login not working**
   - Check if user was created successfully
   - Verify password is correct

3. **Styles not loading**
   - Check static file serving
   - Verify CSS file paths

4. **JavaScript errors**
   - Check browser console for errors
   - Ensure Bootstrap JS is loaded

## Contributing

1. Fork the project
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is for educational purposes. Please ensure compliance with healthcare data regulations when using in production.

## Support

For issues and questions:
1. Check the troubleshooting section
2. Review the code comments
3. Test with different browsers
4. Verify all dependencies are installed

---

**Disclaimer**: This system is for educational purposes only. Always consult with qualified healthcare professionals for medical advice and treatment decisions.
