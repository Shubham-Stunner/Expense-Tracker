from flask import Flask, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

# Database connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Shubham@21",   # your MySQL root password
    database="expense_tracker"
)
cursor = db.cursor(dictionary=True)

# Home page: Show all expenses
@app.route('/')
def index():
    cursor.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()
    total = sum([exp['amount'] for exp in expenses]) if expenses else 0
    return render_template('index.html', expenses=expenses, total=total)

# Add expense
@app.route('/add', methods=['GET', 'POST'])
def add_expense():
    if request.method == 'POST':
        category = request.form['category']
        amount = request.form['amount']
        description = request.form['description']

        cursor.execute(
            "INSERT INTO expenses (category, amount, description) VALUES (%s, %s, %s)",
            (category, amount, description)
        )
        db.commit()
        return redirect(url_for('index'))
    return render_template('add_expense.html')

# Delete expense
@app.route('/delete/<int:id>')
def delete_expense(id):
    cursor.execute("DELETE FROM expenses WHERE id = %s", (id,))
    db.commit()
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
