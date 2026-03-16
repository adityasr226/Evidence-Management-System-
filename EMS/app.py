from flask import Flask, render_template, request, redirect, url_for, flash
import hashlib

app = Flask(__name__)
app.secret_key = b'_5#y2L"F4Q8z\n\xec]/'

class User:
    def __init__(self, username, mobile, email, password):
        self.username = username
        self.mobile = mobile
        self.email = email
        self.password = password

users = []

def save_user(username, mobile, email, password):
    user = User(username, mobile, email, password)
    users.append(user)

@app.route('/')
def index():
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        for user in users:
            if user.username == username and user.password == hashlib.sha256(password.encode()).hexdigest():
                return redirect(url_for('dashboard'))
        flash('Invalid username or password', 'error')
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        mobile = request.form['mobile']
        email = request.form['email']
        password = hashlib.sha256(request.form['password'].encode()).hexdigest()
        if not any(user.username == username for user in users):
            save_user(username, mobile, email, password)
            flash('Account created successfully. Please login.', 'success')
            return redirect(url_for('login'))
        else:
            flash('Username already exists. Please choose a different one.', 'error')
    return render_template('signup.html')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/view_profile')
def view_profile():
    logged_in_username = "user1"  # Example username, replace with actual authentication logic
    user = next((user for user in users if user.username == logged_in_username), None)
    if user:
        return render_template('view_profile.html', user=user)
    else:
        flash('User not found', 'error')
        return redirect(url_for('dashboard'))

@app.route('/upload_evidence')
def upload_evidence():
    return render_template('upload_evidence.html')

@app.route('/check_evidence')
def check_evidence():
    return render_template('check_evidence.html')

@app.route('/send_evidence')
def send_evidence():
    return render_template('send_evidence.html')

if __name__ == '__main__':
    app.run(debug=True)
