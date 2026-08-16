# Fixed admin login logic with case-insensitive username check

# Replace the admin_login function in app.py with this version

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    """Admin login page"""
    if current_user.is_authenticated:
        return redirect(url_for('admin_dashboard'))
    
    form = LoginForm()
    if form.validate_on_submit():
        # Case-insensitive username lookup
        user = User.query.filter(
            db.func.lower(User.username) == db.func.lower(form.username.data)
        ).first()
        
        if user and user.role == 'admin' and bcrypt.check_password_hash(user.password_hash, form.password.data):
            login_user(user)
            record_login_attempt(form.username.data, True, user.id)
            next_page = request.args.get('next')
            return redirect(next_page or url_for('admin_dashboard'))
        elif user and user.role != 'admin':
            record_login_attempt(form.username.data, False, user.id)
            flash('Access denied. Admin privileges required.', 'danger')
        else:
            record_login_attempt(form.username.data, False)
            flash('Invalid username or password', 'danger')
    
    return render_template('admin/login.html', form=form)
