from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

# Create DB if not exists
def init_db():
    conn = sqlite3.connect('orders.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS orders
                 (id INTEGER PRIMARY KEY AUTOINCREMENT,
                  name TEXT,
                  phone TEXT,
                  product TEXT,
                  quantity TEXT,
                  message TEXT)''')
    conn.commit()
    conn.close()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/order', methods=['POST'])
def order():
    data = request.form
    conn = sqlite3.connect('orders.db')
    c = conn.cursor()

    c.execute("INSERT INTO orders (name, phone, product, quantity, message) VALUES (?, ?, ?, ?, ?)",
              (data['name'], data['phone'], data['product'], data['quantity'], data['message']))

    conn.commit()
    conn.close()

    return render_template('success.html')

if __name__ == '__main__':
    init_db()
    app.run(debug=True)