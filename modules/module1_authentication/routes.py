from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, logout_user, login_required, current_user

from modules.module1_authentication import db
from modules.module1_authentication.models import User

auth = Blueprint('auth', __name__)


# USER REGISTRATION
@auth.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        full_name = request.form.get('full_name').strip()
        email = request.form.get('email').strip().lower()
        password = request.form.get('password')

        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash('Email already registered!')
            return redirect(url_for('auth.register'))

        new_user = User(
            full_name=full_name,
            email=email
        )

        new_user.set_password(password)

        db.session.add(new_user)
        db.session.commit()

        flash('Registration successful! Please login.')

        return redirect(url_for('auth.login'))

    return render_template('auth/register.html')


# USER LOGIN
@auth.route('/login', methods=['GET', 'POST'])
def login():

    if current_user.is_authenticated:
        return redirect(url_for('auth.dashboard'))

    if request.method == 'POST':

        email = request.form.get('email').strip().lower()
        password = request.form.get('password')

        user = User.query.filter_by(email=email).first()

        if user and user.check_password(password):

            login_user(user)

            flash('Welcome, ' + user.full_name + '!')

            return redirect(url_for('auth.dashboard'))

        else:
            flash('Invalid email or password!')

    return render_template('auth/login.html')


# CUSTOMER DASHBOARD
@auth.route('/dashboard')
@login_required
def dashboard():

    return render_template('auth/dashboard.html')


# USER LOGOUT
@auth.route('/logout')
@login_required
def logout():

    logout_user()

    flash('You have been logged out successfully!')

    return redirect(url_for('home'))