from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

# MySQL Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="companydb"
)

cursor = db.cursor()

# Home Page
@app.route('/')
def home():
    return render_template('index.html')

# Add Employee
@app.route('/add', methods=['POST'])
def add_employee():

    name = request.form['name']
    department = request.form['department']
    salary = request.form['salary']

    query = """
    INSERT INTO employees(name, department, salary)
    VALUES(%s, %s, %s)
    """

    values = (name, department, salary)

    cursor.execute(query, values)
    db.commit()

    return "Employee Added Successfully"

if __name__ == '__main__':
    app.run(debug=True)