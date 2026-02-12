from flask import Flask, request, jsonify, render_template, redirect, url_for, flash

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'  # Yeh random string rakho

# Simple user storage
users = {}

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        if username in users:
            return jsonify({'message': 'User already exists!', 'status': 'error'}), 400
        users[username] = password  # Real ma hash kar
        return jsonify({'message': 'Signup successful!', 'status': 'success'}), 201
    return render_template('signup.html')

@app.route('/api/login', methods=['POST'])  # New API endpoint for login
def api_login():
    data = request.get_json()  # JSON data expect karay chhegi
    username = data.get('username')
    password = data.get('password')
    if username in users and users[username] == password:
        return jsonify({'message': 'Login successful!', 'status': 'success'}), 200
    return jsonify({'message': 'Invalid credentials!', 'status': 'error'}), 401

@app.route('/api/signup', methods=['POST'])  # New API endpoint for signup
def api_signup():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    if username in users:
        return jsonify({'message': 'User already exists!', 'status': 'error'}), 400
    users[username] = password
    return jsonify({'message': 'Signup successful!', 'status': 'success'}), 201

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

if __name__ == '__main__':
    app.run(debug=True)