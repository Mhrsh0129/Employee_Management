# Import tkinter library for GUI
import tkinter as tk
from tkinter import ttk, messagebox
from datetime import datetime
from database.employee_operations import Employee

# Main GUI class
class EmployeeGUI:
    
    def __init__(self, window):
        self.window = window
        self.window.title("Employee Management System")
        self.window.geometry("900x500")
        
        # Connect to database
        try:
            self.employee = Employee()
        except Exception as error:
            messagebox.showerror("Error", f"Database Error:\n{error}")
            self.window.destroy()
            return
        
        # Create the GUI
        self.setup()
    
    def setup(self):
        # Title
        tk.Label(self.window, text="Employee Management System", font=("Arial", 16, "bold")).pack(pady=10)
        
        # Buttons
        btn_frame = tk.Frame(self.window)
        btn_frame.pack(pady=5)
        tk.Button(btn_frame, text="Add", command=self.add_window, width=12).pack(side=tk.LEFT, padx=3)
        tk.Button(btn_frame, text="Remove", command=self.remove_window, width=12).pack(side=tk.LEFT, padx=3)
        tk.Button(btn_frame, text="Promote", command=self.promote_window, width=12).pack(side=tk.LEFT, padx=3)
        tk.Button(btn_frame, text="Refresh", command=self.show_employees, width=12).pack(side=tk.LEFT, padx=3)
        
        # Table frame
        table_frame = tk.Frame(self.window)
        table_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Create table
        scroll_y = ttk.Scrollbar(table_frame)
        scroll_y.pack(side=tk.RIGHT, fill=tk.Y)
        
        scroll_x = ttk.Scrollbar(table_frame, orient=tk.HORIZONTAL)
        scroll_x.pack(side=tk.BOTTOM, fill=tk.X)
        
        self.table = ttk.Treeview(
            table_frame,
            columns=("ID", "Name", "Email", "Phone", "Position", "Salary", "Hire Date"),
            show="headings",
            yscrollcommand=scroll_y.set,
            xscrollcommand=scroll_x.set
        )
        
        scroll_y.config(command=self.table.yview)
        scroll_x.config(command=self.table.xview)
        
        # Set columns
        cols = {"ID": 50, "Name": 120, "Email": 150, "Phone": 100, "Position": 120, "Salary": 80, "Hire Date": 100}
        for col, width in cols.items():
            self.table.heading(col, text=col)
            self.table.column(col, width=width)
        
        self.table.pack(fill=tk.BOTH, expand=True)
        
        # Load data
        self.show_employees()
    
    def add_window(self):
        win = tk.Toplevel(self.window)
        win.title("Add Employee")
        win.geometry("400x300")
        
        fields = [("Name:", "name"), ("Email:", "email"), ("Phone:", "phone"), 
                  ("Position:", "pos"), ("Salary:", "sal"), ("Hire Date:", "date")]
        
        entries = {}
        for i, (label, key) in enumerate(fields):
            tk.Label(win, text=label, font=("Arial", 10)).grid(row=i, column=0, sticky="w", padx=10, pady=5)
            entry = tk.Entry(win, font=("Arial", 10), width=30)
            entry.grid(row=i, column=1, padx=10, pady=5)
            entries[key] = entry
        
        entries["date"].insert(0, datetime.now().strftime("%Y-%m-%d"))
        
        def save():
            try:
                data = [entries[k].get().strip() for k in ["name", "email", "phone", "pos", "sal", "date"]]
                if not all(data):
                    messagebox.showerror("Error", "Fill all fields!")
                    return
                data[4] = float(data[4])
                success, msg = self.employee.add_employee(*data)
                if success:
                    messagebox.showinfo("Success", msg)
                    win.destroy()
                    self.show_employees()
                else:
                    messagebox.showerror("Error", msg)
            except ValueError:
                messagebox.showerror("Error", "Invalid salary or date!")
        
        tk.Button(win, text="Save", command=save, width=15).grid(row=6, column=0, columnspan=2, pady=20)
    
    def remove_window(self):
        win = tk.Toplevel(self.window)
        win.title("Remove Employee")
        win.geometry("300x150")
        
        tk.Label(win, text="Employee ID:", font=("Arial", 10)).pack(pady=10)
        entry = tk.Entry(win, font=("Arial", 10), width=20)
        entry.pack(pady=5)
        
        def delete():
            try:
                emp_id = int(entry.get().strip())
                if messagebox.askyesno("Confirm", "Remove this employee?"):
                    success, msg = self.employee.remove_employee(emp_id)
                    if success:
                        messagebox.showinfo("Success", msg)
                        win.destroy()
                        self.show_employees()
                    else:
                        messagebox.showerror("Error", msg)
            except ValueError:
                messagebox.showerror("Error", "Invalid ID!")
        
        tk.Button(win, text="Delete", command=delete, width=15).pack(pady=10)
    
    def promote_window(self):
        win = tk.Toplevel(self.window)
        win.title("Promote Employee")
        win.geometry("350x200")
        
        fields = [("Employee ID:", "id"), ("New Position:", "pos"), ("New Salary:", "sal")]
        entries = {}
        
        for i, (label, key) in enumerate(fields):
            tk.Label(win, text=label, font=("Arial", 10)).grid(row=i, column=0, sticky="w", padx=10, pady=10)
            entry = tk.Entry(win, font=("Arial", 10), width=25)
            entry.grid(row=i, column=1, padx=10, pady=10)
            entries[key] = entry
        
        def update():
            try:
                emp_id = int(entries["id"].get().strip())
                pos = entries["pos"].get().strip()
                sal = float(entries["sal"].get().strip())
                if not (pos and emp_id and sal):
                    messagebox.showerror("Error", "Fill all fields!")
                    return
                success, msg = self.employee.promote_employee(emp_id, pos, sal)
                if success:
                    messagebox.showinfo("Success", msg)
                    win.destroy()
                    self.show_employees()
                else:
                    messagebox.showerror("Error", msg)
            except ValueError:
                messagebox.showerror("Error", "Invalid input!")
        
        tk.Button(win, text="Update", command=update, width=15).grid(row=3, column=0, columnspan=2, pady=20)
    
    def show_employees(self):
        # Clear table
        for row in self.table.get_children():
            self.table.delete(row)
        
        # Get employees
        success, data = self.employee.get_all_employees()
        
        if not success:
            messagebox.showerror("Error", data)
            return
        
        if not data:
            return
        
        # Add to table
        for emp in data:
            self.table.insert("", "end", values=emp)
    
    def on_closing(self):
        if messagebox.askokcancel("Quit", "Close application?"):
            self.employee.close()
            self.window.destroy()