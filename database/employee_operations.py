from database.db_connection import Database


class Employee:
    def __init__(self):
        self.db = Database()
        if not self.db.connect():
            raise Exception("Database connection failed")
    
    def add_employee(self, name, email, phone, position, salary, hire_date):
        try:
            sql = "INSERT INTO employees (name, email, phone, position, salary, hire_date) VALUES (%s, %s, %s, %s, %s, %s)"
            values = (name, email, phone, position, salary, hire_date)
            
            self.db.cursor.execute(sql, values)
            
            self.db.connection.commit()
            
            return True, f"✓ Employee '{name}' added successfully!"
        except Exception as error:
            return False, f"✗ Error adding employee: {error}"
    
    def remove_employee(self, emp_id):
        try:
            sql = "SELECT name FROM employees WHERE emp_id = %s"
            self.db.cursor.execute(sql, (emp_id,))
            result = self.db.cursor.fetchone()
            
            if result is None:
                return False, f"✗ Employee with ID {emp_id} not found"
            
            emp_name = result[0]
            
            sql = "DELETE FROM employees WHERE emp_id = %s"
            self.db.cursor.execute(sql, (emp_id,))
            self.db.connection.commit()
            
            return True, f"✓ Employee '{emp_name}' removed successfully!"
        except Exception as error:
            return False, f"✗ Error removing employee: {error}"
    
    def promote_employee(self, emp_id, new_position, new_salary):
        try:
            sql = "SELECT name, position, salary FROM employees WHERE emp_id = %s"
            self.db.cursor.execute(sql, (emp_id,))
            result = self.db.cursor.fetchone()
            
            if result is None:
                return False, f"✗ Employee with ID {emp_id} not found"
            
            emp_name = result[0]
            old_position = result[1]
            old_salary = result[2]
            
            sql = "UPDATE employees SET position = %s, salary = %s WHERE emp_id = %s"
            self.db.cursor.execute(sql, (new_position, new_salary, emp_id))
            self.db.connection.commit()
            
            message = (f"✓ Employee '{emp_name}' promoted successfully!\n"
                      f"Old Position: {old_position} → New Position: {new_position}\n"
                      f"Old Salary: ${old_salary} → New Salary: ${new_salary}")
            return True, message
        except Exception as error:
            return False, f"✗ Error promoting employee: {error}"
    
    def get_all_employees(self):
        try:
            sql = "SELECT * FROM employees ORDER BY emp_id"
            self.db.cursor.execute(sql)
            employees = self.db.cursor.fetchall()
            
            if employees:
                return True, employees
            else:
                return True, []
        except Exception as error:
            return False, f"✗ Error fetching employees: {error}"
    
    def get_employee_by_id(self, emp_id):
        try:
            sql = "SELECT * FROM employees WHERE emp_id = %s"
            self.db.cursor.execute(sql, (emp_id,))
            employee = self.db.cursor.fetchone()
            
            if employee is None:
                return False, f"✗ Employee with ID {emp_id} not found"
            
            return True, employee
        except Exception as error:
            return False, f"✗ Error fetching employee: {error}"
    
    def close(self):
        self.db.disconnect()