from flask import Flask, render_template, request, redirect, session, url_for
from flask_bcrypt import Bcrypt
import sqlite3
import re
import pyotp
import qrcode
import io
import base64

app = Flask(__name__)
# CRITICAL: Change this to a random, complex string in production
app.secret_key = "super_secret_session_key_keep_it_safe" 
bcrypt = Bcrypt(app)

# Input Validation Regex (Alphanumeric, 4-20 characters)
USERNAME_PATTERN = r"^[a-zA-Z0-9_]{4,20}$"

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row  # Allows accessing columns by name
    return conn


### 1. USER REGISTRATION ###
@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')

        # Input Validation
        if not re.match(USERNAME_PATTERN, username):
            return "Invalid Username. Must be 4-20 alphanumeric characters or underscores.", 400
        
        if len(password) < 8:
            return "Password too weak. Minimum 8 characters required.", 400

        # Password Hashing
        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            
            # Parameterized Query (SQL Injection Protection)
            cursor.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                (username, hashed_password)
            )
            conn.commit()
            conn.close()
            
            # Redirect to 2FA Setup upon successful registration
            session['registration_username'] = username
            return redirect(url_for('setup_2fa'))
            
        except sqlite3.IntegrityError:
            return "Username already exists.", 400

    return render_template('register.html')


### 2. TWO-FACTOR AUTHENTICATION SETUP ###
@app.route('/setup-2fa')
def setup_2fa():
    username = session.get('registration_username')
    if not username:
        return redirect(url_for('register'))

    # Generate a unique TOTP secret for the user
    secret = pyotp.random_base32()
    
    # Save the secret temporarily in session until verified
    session['temp_2fa_secret'] = secret

    # Create a provisioning URI for authenticator apps (Google Authenticator, Authy)
    totp = pyotp.TOTP(secret)
    provisioning_uri = totp.provisioning_uri(name=username, issuer_name="SecureApp")

    # Generate QR Code image to display on frontend
    qr = qrcode.QRCode(box_size=4, border=2)
    qr.add_data(provisioning_uri)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    
    # Stream image to string format
    buf = io.BytesIO()
    img.save(buf)
    qr_code_b64 = base64.b64encode(buf.getvalue()).decode('utf-8')

    return render_template('setup_2fa.html', qr_code=qr_code_b64, secret=secret)


@app.route('/verify-setup', methods=['POST'])
def verify_setup():
    username = session.get('registration_username')
    temp_secret = session.get('temp_2fa_secret')
    token = request.form.get('token', '').strip()

    if not username or not temp_secret:
        return redirect(url_for('register'))

    totp = pyotp.TOTP(temp_secret)
    if totp.verify(token):
        # Token matches! Permanently save secret to the database
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("UPDATE users SET twofa_secret = ? WHERE username = ?", (temp_secret, username))
        conn.commit()
        conn.close()

        # Clean up temporary registration sessions
        session.pop('registration_username', None)
        session.pop('temp_2fa_secret', None)
        
        return "Registration & 2FA Setup Complete! You can now <a href='/login'>Login</a>."
    else:
        return "Invalid OTP token. Please try scanning the QR code again.", 400


### 3. USER LOGIN ###
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        token = request.form.get('token', '').strip()

        conn = get_db_connection()
        cursor = conn.cursor()
        # Parameterized query protects against malicious entries
        cursor.execute("SELECT * FROM users WHERE username = ?", (username,))
        user = cursor.fetchone()
        conn.close()

        # Phase 1: Verify Password
        if user and bcrypt.check_password_hash(user['password'], password):
            
            # Phase 2: Verify 2FA Token
            totp = pyotp.TOTP(user['twofa_secret'])
            if totp.verify(token):
                # Establishing Secure Session Management
                session['user'] = user['username']
                return redirect(url_for('dashboard'))
            else:
                return "Invalid 2FA Token.", 401

        return "Invalid Username or Password.", 401

    return render_template('login.html')


### 4. PROTECTED DASHBOARD ###
@app.route('/dashboard')
def dashboard():
    # Session access control guard
    if 'user' not in session:
        return redirect(url_for('login'))
    
    return render_template('dashboard.html', username=session['user'])


### 5. LOGOUT ###
@app.route('/logout')
def logout():
    # Clear session entirely to prevent session fixation attacks
    session.clear()
    return redirect(url_for('login'))


if __name__ == "__main__":
    app.run(debug=True)