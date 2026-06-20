# 🔐 Secure Login System

## 📌 Project Overview

The **Secure Login System** is a web application designed to provide secure user authentication and account management. It implements industry-standard security practices such as password hashing, input validation, session management, and protection against SQL injection attacks.

This project demonstrates how to build a secure login mechanism that helps protect user accounts from unauthorized access and common web vulnerabilities.

---

## ✨ Features

* 👤 User Registration
* 🔑 User Login
* 🔒 Password Hashing using **Bcrypt** or **Argon2**
* 🛡️ Input Validation
* 🚫 SQL Injection Protection using Parameterized Queries
* 📂 Session Management
* 🚪 Secure Logout Functionality
* 🔐 Optional Two-Factor Authentication (2FA)

---

## 🛠️ Technologies Used

* **Python**
* **Flask**
* **SQLite / MySQL**
* **Bcrypt / Argon2**
* **HTML, CSS**
* **PyOTP** (for optional 2FA)

---

## 📂 Project Structure

```text
secure-login-system/
│
├── app.py
├── database.db
├── requirements.txt
│
├── templates/
│   ├── register.html
│   ├── login.html
│   └── dashboard.html
│
└── static/
    └── style.css
```

---

## ⚙️ How It Works

### 1. User Registration

* Users create an account with a username and password.
* Passwords are hashed before being stored in the database.
* Input validation ensures data integrity.

### 2. User Login

* Users enter their credentials.
* The system verifies the password against the stored hash.
* A session is created upon successful authentication.

### 3. Session Management

* Authenticated users can access protected pages.
* Sessions maintain login status.
* Users can securely log out at any time.

### 4. Optional Two-Factor Authentication

* Users can enable OTP-based verification.
* Access is granted only after successful OTP validation.

---

## 🔒 Security Features

### Password Hashing

Passwords are never stored in plain text. They are securely hashed using **Bcrypt** or **Argon2** before being saved.

### SQL Injection Protection

Parameterized queries are used to prevent malicious SQL commands from being executed.

### Input Validation

User inputs are validated to reduce the risk of invalid or malicious data.

### Session Security

Sessions ensure that only authenticated users can access protected resources.

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/your-username/secure-login-system.git
cd secure-login-system
```

### Install Dependencies

```bash
pip install flask flask-bcrypt flask-login
```

Optional 2FA support:

```bash
pip install pyotp qrcode
```

---

## ▶️ Running the Application

```bash
python app.py
```

Open your browser and navigate to:

```text
http://127.0.0.1:5000
```

---

## 🎯 Expected Outcome

A secure login system with:

* Hashed password storage
* Input validation
* SQL injection protection
* Secure session management
* Logout functionality
* Optional Two-Factor Authentication

These features significantly reduce unauthorized access and help protect user accounts from common security threats.

---

## 📚 Learning Outcomes

Through this project, you will learn:

* Secure user authentication
* Password hashing techniques
* Session management in web applications
* SQL injection prevention
* Input validation methods
* Two-Factor Authentication implementation
* Secure coding best practices

---

## 🌟 Future Enhancements

* Email Verification
* Password Reset Functionality
* Account Lockout After Failed Attempts
* CSRF Protection
* Password Strength Meter
* Remember Me Feature
* Admin Dashboard
* PostgreSQL/MySQL Integration
* Docker Deployment

---

## 👨‍💻 Author

**Praneeth Vakiti**

---

## 📄 License

This project is licensed under the MIT License.

---


