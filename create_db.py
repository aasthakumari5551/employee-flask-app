import pymysql

# Your AWS RDS connection details
customhost = "employee.c9wkkgu4abe2.ap-south-1.rds.amazonaws.com"
customuser = "admin"
custompass = "YourPasswordHere"  # <-- Replace with your actual RDS password

try:
    conn = pymysql.connect(
        host=customhost,
        user=customuser,
        password=custompass
    )
    cursor = conn.cursor()

    cursor.execute("CREATE DATABASE employee;")
    print("✅ Database 'employee' created successfully!")

except Exception as e:
    print("❌ Error:", e)

finally:
    if conn:
        conn.close()
