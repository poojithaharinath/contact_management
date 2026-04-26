# ContactHub - Contact Management System

A premium, full-stack contact management application built with Python and Flask.

## 🚀 Features
- **Full CRUD Operations**: Create, Read, Update, and Delete contacts.
- **Persistent Storage**: Uses SQLite for local, reliable data storage.
- **Advanced Validation**:
  - Email format validation (Regex).
  - Phone number format validation.
  - Duplicate detection (prevents identical emails or phone numbers).
  - Required field enforcement.
- **Premium UI**: Modern dark-mode interface with glassmorphism, responsive grid, and smooth CSS transitions.

## 🛠️ Tech Stack
- **Backend**: Python 3.x, Flask
- **Database**: SQLite3
- **Frontend**: HTML5, Vanilla CSS3 (Custom Design), JavaScript (ES6 Fetch API)

## 📦 Installation & Execution
1. **Clone/Download** the project files.
2. **Install Dependencies**:
   ```bash
   pip install flask
   ```
3. **Run the Application**:
   ```bash
   python app.py
   ```
4. **Access the Web Interface**:
   Open your browser and navigate to `http://127.0.0.1:5000`

## 🎥 Recording Guide (Demo Script)
To record a perfect demo for your assignment:
1. **Introduction**: Briefly explain the tech stack (Python, Flask, SQLite).
2. **Create**: Click "+ Add Contact", enter details, and show the "Success" toast.
3. **Read**: Point out how the contact appears instantly in the grid.
4. **Update**: Click "Edit" on a contact, change the phone number, and save.
5. **Delete**: Click the "Delete" button and confirm.
6. **Validation**: Try adding a contact with an existing email to show the error message.
