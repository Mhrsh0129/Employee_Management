import tkinter as tk
from interface.employee_gui import EmployeeGUI

def main():
    window = tk.Tk()
    app = EmployeeGUI(window)
    window.protocol("WM_DELETE_WINDOW", app.on_closing)
    window.mainloop()

if __name__ == "__main__":
    main()