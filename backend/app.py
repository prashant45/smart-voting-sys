from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from deepface import DeepFace
import os
import json

app = Flask(__name__)
app.secret_key = 'supersecretkey'
os.makedirs('uploads', exist_ok=True)

# Persistent storage file
DATA_FILE = 'voting_data.json'

# Default structure
default_data = {
    "title": "Election 2025",
    "candidates": [],
    "votes": {}
}

# Load or initialize data
def load_data():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, 'r') as f:
            return json.load(f)
    return default_data.copy()

def save_data(data):
    with open(DATA_FILE, 'w') as f:
        json.dump(data, f, indent=4)

voting_data = load_data()

# -----------------------
# FACE VERIFICATION FLOW
# -----------------------

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/verify', methods=['POST'])
def verify():
    id_card = request.files.get('id_card')
    if not id_card:
        return "No ID card uploaded", 400
    id_path = os.path.join('uploads', 'id_card.jpg')
    id_card.save(id_path)
    return render_template('verify.html')

@app.route('/verify_face', methods=['POST'])
def verify_face():
    live_capture = request.files.get('live_capture')
    if not live_capture:
        return jsonify({'success': False, 'message': 'No live photo received.'}), 400
    live_path = os.path.join('uploads', 'live_capture.jpg')
    live_capture.save(live_path)
    try:
        result = DeepFace.verify(img1_path='uploads/id_card.jpg', img2_path=live_path)
        if result.get('verified'):
            return jsonify({'success': True, 'message': 'Face verified successfully!'})
        else:
            return jsonify({'success': False, 'message': 'Face verification failed!'})
    except Exception as e:
        return jsonify({'success': False, 'message': f'Error: {str(e)}'})

# -----------------------
# VOTING LOGIC
# -----------------------

@app.route('/voting', methods=['GET', 'POST'])
def voting():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        if username == 'admin' and password == '12345':
            session['role'] = 'admin'
            return redirect(url_for('voting'))
        else:
            return render_template('voting.html', role='voter', voting_data=voting_data, login_failed=True)

    role = session.get('role', 'voter')
    return render_template('voting.html', role=role, voting_data=voting_data)

@app.route('/logout')
def logout():
    session.pop('role', None)
    return redirect(url_for('voting'))

@app.route('/add_candidate', methods=['POST'])
def add_candidate():
    if session.get('role') != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403

    name = request.json.get('name')
    if name and name not in voting_data["candidates"]:
        voting_data["candidates"].append(name)
        voting_data["votes"][name] = 0
        save_data(voting_data)
    return jsonify(voting_data)

@app.route('/set_title', methods=['POST'])
def set_title():
    if session.get('role') != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403

    title = request.json.get('title')
    if title:
        voting_data["title"] = title
        save_data(voting_data)
    return jsonify(voting_data)

@app.route('/vote', methods=['POST'])
def vote():
    name = request.json.get('candidate')
    if name in voting_data["votes"]:
        voting_data["votes"][name] += 1
        save_data(voting_data)
    return jsonify({'status': 'success'})

@app.route('/results')
def results():
    # Only admin can access this API
    if session.get('role') != 'admin':
        return jsonify({'error': 'Unauthorized'}), 403
    return jsonify(voting_data)

if __name__ == '__main__':
    app.run(debug=True)
