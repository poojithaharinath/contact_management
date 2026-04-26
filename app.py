from flask import Flask, render_template, request, jsonify
from database import init_db, get_db_connection
import sqlite3
import re

app = Flask(__name__)

# Initialize DB on startup
init_db()

def validate_email(email):
    return re.match(r"[^@]+@[^@]+\.[^@]+", email)

def validate_phone(phone):
    # Basic phone validation: digits, plus, dashes, spaces
    return re.match(r"^\+?[\d\s\-]{10,20}$", phone)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/contacts', methods=['GET'])
def get_contacts():
    conn = get_db_connection()
    contacts = conn.execute('SELECT * FROM contacts ORDER BY id DESC').fetchall()
    conn.close()
    return jsonify([dict(ix) for ix in contacts])

@app.route('/api/contacts', methods=['POST'])
def add_contact():
    data = request.json
    first_name = data.get('first_name', '').strip()
    last_name = data.get('last_name', '').strip()
    email = data.get('email', '').strip()
    phone = data.get('phone', '').strip()

    if not all([first_name, last_name, email, phone]):
        return jsonify({'error': 'All fields are required'}), 400
    
    if not validate_email(email):
        return jsonify({'error': 'Invalid email format'}), 400
    
    if not validate_phone(phone):
        return jsonify({'error': 'Invalid phone number format'}), 400

    try:
        conn = get_db_connection()
        # Check for existing email or phone
        existing = conn.execute('SELECT email, phone FROM contacts WHERE email=? OR phone=?', (email, phone)).fetchone()
        if existing:
            if existing['email'] == email:
                return jsonify({'error': 'Email already exists'}), 400
            if existing['phone'] == phone:
                return jsonify({'error': 'Phone number already exists'}), 400

        conn.execute('INSERT INTO contacts (first_name, last_name, email, phone) VALUES (?, ?, ?, ?)',
                     (first_name, last_name, email, phone))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Contact added successfully'}), 201
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/contacts/<int:id>', methods=['PUT'])
def update_contact(id):
    data = request.json
    first_name = data.get('first_name', '').strip()
    last_name = data.get('last_name', '').strip()
    email = data.get('email', '').strip()
    phone = data.get('phone', '').strip()

    if not validate_email(email):
        return jsonify({'error': 'Invalid email format'}), 400
    
    if not validate_phone(phone):
        return jsonify({'error': 'Invalid phone number format'}), 400

    try:
        conn = get_db_connection()
        # Check for existing email or phone in OTHER records
        existing = conn.execute('SELECT email, phone FROM contacts WHERE (email=? OR phone=?) AND id != ?', (email, phone, id)).fetchone()
        if existing:
            if existing['email'] == email:
                return jsonify({'error': 'Email already exists'}), 400
            if existing['phone'] == phone:
                return jsonify({'error': 'Phone number already exists'}), 400

        conn.execute('UPDATE contacts SET first_name=?, last_name=?, email=?, phone=? WHERE id=?',
                     (first_name, last_name, email, phone, id))
        conn.commit()
        conn.close()
        return jsonify({'message': 'Contact updated successfully'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/contacts/<int:id>', methods=['DELETE'])
def delete_contact(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM contacts WHERE id=?', (id,))
    conn.commit()
    conn.close()
    return jsonify({'message': 'Contact deleted successfully'})

if __name__ == '__main__':
    app.run(debug=True)
