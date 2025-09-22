# 💰 Expense Tracker

A simple three-tier **web application** built with **Flask (Python)**, **MySQL**, and **HTML/CSS** to help you manage daily expenses.
Users can add, view, and delete expense records with an easy-to-use interface.

---

## 🚀 Features

* View all expenses in a clean and modern table
* Add new expenses with category, amount, and description
* Delete expenses you no longer need
* Auto-generated timestamp for each expense
* Displays the total of all recorded expenses

---

## 🛠 Tech Stack

* **Frontend:** HTML, CSS (Jinja2 templates)
* **Backend:** Flask (Python)
* **Database:** MySQL

---

## 📂 Project Structure

```
Expense-Tracker/
│
├── app.py                  # Main Flask application
├── templates/
│   ├── index.html          # Homepage (list of expenses)
│   └── add_expense.html    # Form to add new expenses
├── static/
│   └── style.css           # CSS for styling
└── README.md               # Project documentation
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/your-username/expense-tracker.git
cd expense-tracker
```

### 2. Install dependencies

Make sure you have Python 3 installed, then run:

```bash
pip install flask mysql-connector-python
```

### 3. Set up the database

Open MySQL and run:

```sql
CREATE DATABASE expense_tracker;

USE expense_tracker;

CREATE TABLE expenses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category VARCHAR(50) NOT NULL,
    amount DECIMAL(10,2) NOT NULL,
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### 4. Update database credentials

In `app.py`, make sure to set your MySQL username and password:

```python
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="your_password",
    database="expense_tracker"
)
```

### 5. Run the app

```bash
python app.py
```

Visit: [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---

## 📸 Screenshots

**Homepage**
<img width="1783" height="879" alt="image" src="https://github.com/user-attachments/assets/5129fd07-8551-4a5f-8619-a0229ba4edf9" />
*Display of all expenses and total.*

**Add Expense Page**
<img width="1787" height="920" alt="Screenshot 2025-09-22 213220" src="https://github.com/user-attachments/assets/98313da7-feb4-4c5c-bc34-ca067c939af2" />
*Form to add new expenses.*

---

## 🔮 Future Enhancements

* Edit/update expenses
* Category-wise filtering and reports
* Export expenses to CSV/PDF
* User authentication (login/signup)

---

## 📜 License

This project is open-source and free to use for learning purposes.
