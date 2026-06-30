from flask import Flask, render_template, request, redirect, url_for
import os
import sqlite3

app = Flask(__name__)

DB_path = os.path.join(os.path.dirname(__file__), "example.db")


def init_db():
    conn = sqlite3.connect(DB_path)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL,
            age INTEGER NOT NULL
        )
    ''')
    conn.commit()
    conn.close()

def get_users(search=None):
    conn = sqlite3.connect(DB_path)
    cursor = conn.cursor()
    if search:
        cursor.execute(
            'SELECT * FROM users WHERE LOWER(name) LIKE ?',
            ('%' + search.lower() + '%',)
        )
    else:
        cursor.execute('SELECT * FROM users')
    users = cursor.fetchall()
    conn.close()
    return users

def get_user_by_id(id):
    conn = sqlite3.connect(DB_path)
    cursor = conn.cursor()
    cursor.execute('SELECT * FROM users WHERE id = ?', (id,))
    user = cursor.fetchone()
    conn.close()
    return user

def add_user(name, age):
    conn = sqlite3.connect(DB_path)
    cursor = conn.cursor()
    cursor.execute('INSERT INTO users (name, age) VALUES (?, ?)', (name, age))
    conn.commit()
    conn.close()

def update_user(id, name, age):
    conn = sqlite3.connect(DB_path)
    cursor = conn.cursor()
    cursor.execute('UPDATE users SET name = ?, age = ? WHERE id = ?', (name, age, id))
    conn.commit()
    conn.close()

def delete_user(id):
    conn = sqlite3.connect(DB_path)
    cursor = conn.cursor()
    cursor.execute('DELETE FROM users WHERE id = ?', (id,))
    conn.commit()
    conn.close()

def validate_user_input(name, age):
    if not name or not name.strip():
        return False, "Name cannot be empty.", None

    if len(name.strip()) > 50:
        return False, "Name is too long.", None

    if not age or not str(age).strip():
        return False, "Age cannot be empty.", None

    try:
        age_int = int(age)
    except (ValueError, TypeError):
        return False, "Age must be a whole number.", None

    if age_int < 0 or age_int > 150:
        return False, "Age must be a realistic number between 0 and 150.", None

    return True, None, age_int

@app.route('/')
def index():
    search = request.args.get('search', '').strip()
    users = get_users(search if search else None)
    return render_template('index.html', users=users, search=search, error=None)

@app.route('/search_users')
def search_users_route():
    search = request.args.get('search', '').strip()
    users = get_users(search if search else None)
    return render_template('_user_list.html', users=users, search=search)

@app.route('/add_user', methods=['POST'])
def add_user_route():
    name = request.form.get('name', '')
    age = request.form.get('age', '')

    is_valid, error_message, age_int = validate_user_input(name, age)

    if not is_valid:
        users = get_users()
        return render_template('index.html', users=users, search='', error=error_message)

    add_user(name.strip(), age_int)
    return redirect(url_for('index'))

@app.route('/update_user/<int:id>', methods=['GET', 'POST'])
def update_user_route(id):
    if request.method == 'POST':
        name = request.form.get('name', '')
        age = request.form.get('age', '')

        is_valid, error_message, age_int = validate_user_input(name, age)

        if not is_valid:
            user = get_user_by_id(id)
            if user is None:
                return redirect(url_for('index'))
            return render_template('update_user.html', user=user, error=error_message)

        update_user(id, name.strip(), age_int)
        return redirect(url_for('index'))

    user = get_user_by_id(id)
    if user is None:
        return redirect(url_for('index'))
    return render_template('update_user.html', user=user, error=None)

@app.route('/delete_user/<int:id>', methods=['GET'])
def delete_user_route(id):
    delete_user(id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)
