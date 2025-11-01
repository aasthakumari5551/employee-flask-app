from flask import Flask, render_template, request
import pymysql

app = Flask(__name__)

# -------------------------------
# HOME PAGE - Add Employee Form
# -------------------------------
@app.route('/')
def home():
    return render_template('AddEmp.html')


# -------------------------------
# ADD EMPLOYEE ROUTE
# -------------------------------
@app.route('/addemp', methods=['POST'])
def addemp():
    try:
        # Get form data
        required_fields = ['first_name', 'last_name', 'age', 'gender', 'department', 'position', 'hire_date', 'salary']
        form_data = {field: request.form.get(field, '').strip() for field in required_fields}

        if not all(form_data.values()):
            return "Error: All fields are required."

        # Image upload (ignored — not saved)
        image = request.files.get('emp_image')
        if image and image.filename:
            pass  # image received but not stored

        # Connect to RDS MySQL
        connection = pymysql.connect(
            host='employee.c9wkkgu4abe2.ap-south-1.rds.amazonaws.com',
            user='admin',
            password='Admin12345',
            database='employee'
        )

        with connection.cursor() as cursor:
            sql = """
                INSERT INTO employees 
                (first_name, last_name, age, gender, department, position, hire_date, salary)
                VALUES (%s,%s,%s,%s,%s,%s,%s,%s)
            """
            cursor.execute(sql, tuple(form_data.values()))
            connection.commit()
            emp_id = cursor.lastrowid

        connection.close()
        full_name = f"{form_data['first_name']} {form_data['last_name']}"
        return render_template('AddEmpOutput.html', name=full_name, emp_id=emp_id)

    except Exception as e:
        return f"Database error: {e}"


# -------------------------------
# FETCH EMPLOYEE DETAILS ROUTE
# -------------------------------
@app.route('/getemp', methods=['GET', 'POST'])
def getemp():
    if request.method == 'POST':
        emp_id = request.form.get('emp_id')

        if not emp_id:
            return "Error: Employee ID is required."

        try:
            connection = pymysql.connect(
                host='employee.c9wkkgu4abe2.ap-south-1.rds.amazonaws.com',
                user='admin',
                password='Admin12345',
                database='employee'
            )

            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM employees WHERE emp_id = %s", (emp_id,))
                emp = cursor.fetchone()

            connection.close()

            if not emp:
                return render_template('GetEmpOutput.html', emp=None)

            return render_template('GetEmpOutput.html', emp=emp)

        except Exception as e:
            return f"Database error: {e}"

    return render_template('GetEmp.html')


if __name__ == '__main__':
    app.run(debug=True)
