# Import database connection class
from database.db_connection import Database

# This class contains all employee operations
class Employee:
    
    # This function runs when we create a new Employee object
    def __init__(self):
        self.db = Database()
        if not self.db.connect():
            raise Exception("Database connection failed")
    
    # Add a new employee
    def add_employee(self, name, email, phone, position, salary, hire_date):
        try:
            # SQL command to insert employee
            sql = "INSERT INTO employees (name, email, phone, position, salary, hire_date) VALUES (%s, %s, %s, %s, %s, %s)"
            values = (name, email, phone, position, salary, hire_date)
            
            # Execute the insert command
            self.db.cursor.execute(sql, values)
            
            # Save the changes to database
            self.db.connection.commit()
            
            return True, f"✓ Employee '{name}' added successfully!"
        except Exception as error:
            return False, f"✗ Error adding employee: {error}"
    
    # Remove an employee by ID
    def remove_employee(self, emp_id):
        try:
            # First check if employee exists
            sql = "SELECT name FROM employees WHERE emp_id = %s"
            self.db.cursor.execute(sql, (emp_id,))
            result = self.db.cursor.fetchone()
            
            if result is None:
                return False, f"✗ Employee with ID {emp_id} not found"
            
            emp_name = result[0]
            
            # Delete the employee
            sql = "DELETE FROM employees WHERE emp_id = %s"
            self.db.cursor.execute(sql, (emp_id,))
            self.db.connection.commit()
            
            return True, f"✓ Employee '{emp_name}' removed successfully!"
        except Exception as error:
            return False, f"✗ Error removing employee: {error}"
    
    # Update employee position and salary (promotion)
    def promote_employee(self, emp_id, new_position, new_salary):
        try:
            # Get current employee details
            sql = "SELECT name, position, salary FROM employees WHERE emp_id = %s"
            self.db.cursor.execute(sql, (emp_id,))
            result = self.db.cursor.fetchone()
            
            if result is None:
                return False, f"✗ Employee with ID {emp_id} not found"
            
            emp_name = result[0]
            old_position = result[1]
            old_salary = result[2]
            
            # Update the employee record
            sql = "UPDATE employees SET position = %s, salary = %s WHERE emp_id = %s"
            self.db.cursor.execute(sql, (new_position, new_salary, emp_id))
            self.db.connection.commit()
            
            message = (f"✓ Employee '{emp_name}' promoted successfully!\n"
                      f"Old Position: {old_position} → New Position: {new_position}\n"
                      f"Old Salary: ${old_salary} → New Salary: ${new_salary}")
            return True, message
        except Exception as error:
            return False, f"✗ Error promoting employee: {error}"
    
    # Get all employees from database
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
    
    # Get one employee by ID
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
    
    # Close database connection
    def close(self):
        self.db.disconnect()