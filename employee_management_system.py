import mysql.connector

class EmployeeManagementSystem:
    def __init__(self):
        self.con = mysql.connector.connect(
            user="root",
            password="12345",
            host="localhost"
        )
        c = self.con.cursor()
        c.execute("CREATE DATABASE IF NOT EXISTS employee_db")
        c.execute("USE employee_db")

        query = (
            "CREATE TABLE IF NOT EXISTS employees ("
            "employee_id INT PRIMARY KEY, "
            "name VARCHAR(100), "
            "age INT, "
            "department VARCHAR(50), "
            "salary DECIMAL(10,2))"
        )
        c.execute(query)
        self.con.commit()
        c.close()

    def insert_employee(self):
        emp_id = int(input("Enter Employee ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        department = input("Enter Department: ")
        salary = float(input("Enter Salary: "))
        c = self.con.cursor()
        query = "INSERT INTO employees (employee_id, name, age, department, salary) VALUES (%s, %s, %s, %s, %s)"
        data = (emp_id, name, age, department, salary)
        c.execute(query, data)
        self.con.commit()
        print("Employee Data Entered.")
        c.close()

    def display_all(self):
        try:
            c = self.con.cursor()
            query = "SELECT * FROM employees"
            c.execute(query)
            records = c.fetchall()

            if records:
                for row in records:
                    print(row)
            else:
                print("No records found.")
            c.close()
        except mysql.connector.Error as e:
            print("Error:", e)

    def search_employee(self):
        try:
            emp_id = int(input("Enter Employee ID to search: "))
            c = self.con.cursor()
            query = "SELECT * FROM employees WHERE employee_id = %s"
            data = (emp_id,)
            c.execute(query, data)
            record = c.fetchone()

            if record:
                print(record)
            else:
                print("Employee not found")
            c.close()
        except ValueError:
            print("Invalid Employee ID.")
        except mysql.connector.Error as e:
            print("Error:", e)

    def update_salary(self):
        try:
            emp_id = int(input("Enter Employee ID: "))
            new_salary = float(input("Enter New Salary: "))

            c = self.con.cursor()
            query = "UPDATE employees SET salary = %s WHERE employee_id = %s"
            data = (new_salary, emp_id)
            c.execute(query, data)
            self.con.commit()

            print("Number of records updated:", c.rowcount)
            if c.rowcount == 0:
                print("Employee not found.")
            c.close()
        except ValueError:
            print("Invalid input. Please enter valid id.")
        except mysql.connector.Error as e:
            print("Error:", e)

    def delete_employee(self):
        try:
            emp_id = int(input("Enter Employee ID to delete: "))
            c = self.con.cursor()
            query = "DELETE FROM employees WHERE employee_id = %s"
            data = (emp_id,)
            c.execute(query, data)
            self.con.commit()

            if c.rowcount > 0:
                print("Employee record deleted.")
            else:
                print("Employee not found.")
            c.close()
        except ValueError:
            print("Invalid Employee ID.")
        except mysql.connector.Error as e:
            print("Error:", e)

    def high_salary_employees(self):
        try:
            c = self.con.cursor()
            query = "SELECT * FROM employees WHERE salary > %s"
            data = (50000,)
            c.execute(query, data)
            records = c.fetchall()

            if records:
                for row in records:
                    print(row)
            else:
                print("No employees found with salary greater than 50,000.")
            c.close()
        except mysql.connector.Error as e:
            print("Error:", e)

    def department_count(self):
        try:
            c = self.con.cursor()
            query = "SELECT department, COUNT(*) FROM employees GROUP BY department"
            c.execute(query)
            records = c.fetchall()

            if records:
                for row in records:
                    print(f"{row[0]}: {row[1]}")
            else:
                print("No records found.")
            c.close()
        except mysql.connector.Error as e:
            print("Error:", e)

    def second_highest_salary(self):
        try:
            c = self.con.cursor()
            query = (
                "SELECT * FROM employees "
                "WHERE salary = ("
                "SELECT DISTINCT salary FROM employees ORDER BY salary DESC LIMIT 1 OFFSET 1)"
            )
            c.execute(query)
            records = c.fetchall()

            if records:
                for row in records:
                    print(row)
            else:
                print("Second-highest salary does not exist.")
            c.close()
        except mysql.connector.Error as e:
            print("Error:", e)


ems = EmployeeManagementSystem()

if ems.con:
        while True:
            print("Employee Management System")
            print("1. Insert Employee")
            print("2. Display All Employees")
            print("3. Search Employee by ID")
            print("4. Update Employee Salary")
            print("5. Delete Employee")
            print("6. Employees with Salary greater than 50,000")
            print("7. Count Employees by Department")
            print("8. Second-Highest Distinct Salary")
            print("9. Exit")

            ch = input("Enter your choice (1-9): ")
            if ch == "1":
                ems.insert_employee()
            elif ch == "2":
                ems.display_all()
            elif ch == "3":
                ems.search_employee()
            elif ch == "4":
                ems.update_salary()
            elif ch == "5":
                ems.delete_employee()
            elif ch == "6":
                ems.high_salary_employees()
            elif ch == "7":
                ems.department_count()
            elif ch == "8":
                ems.second_highest_salary()
            elif ch == "9":
                ems.con.close()
                print("Exiting")
                break
            else:
                print("Invalid choice.")