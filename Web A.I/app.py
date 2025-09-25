from flask import Flask, render_template, request, redirect, url_for, session, jsonify

import json

import os

from ai import SimpleAI


import sys, os

def resource_path(relative_path):
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

USERS_FILE = resource_path("users.json")





app = Flask(__name__)
app.secret_key = 'supersecretkey'

USERS_FILE = 'users.json'

# Load users or create empty dict
if os.path.exists(USERS_FILE):
    with open(USERS_FILE, 'r') as f:
        users = json.load(f)
else:
    users = {}

def save_users():
    with open(USERS_FILE, 'w') as f:
        json.dump(users, f)

@app.route('/')
def index():
    if 'user' in session:
        return redirect(url_for('chat'))
    else:
        return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'GET':
        return render_template('login.html')
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if username in users and users[username]['password'] == password:
        session['user'] = username
        return '', 200
    else:
        return 'Invalid username or password', 401

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'GET':
        return render_template('register.html')
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if username in users:
        return 'Username already exists', 409
    users[username] = {'password': password}
    save_users()
    return '', 200

@app.route('/chat')
def chat():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('chat.html', user=session['user'])

ai = SimpleAI()

@app.route('/ask', methods=['POST'])
def ask():
    if 'user' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    data = request.get_json()
    user_input = data.get('message')
    if not user_input:
        return jsonify({'error': 'No input provided'}), 400
    reply = ai.respond_to_input(user_input)
    return jsonify({'reply': reply})

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))


if __name__ == "__main__":
    import webbrowser
    webbrowser.open("http://127.0.0.1:5000")
    app.run(debug=True)
