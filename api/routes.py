from fastapi import APIRouter, HTTPException, status
from typing import List
from api.schemas import EmployeeCreate, EmployeePromote, EmployeeResponse, MessageResponse
from database.employee_operations import Employee

router = APIRouter(prefix="/employees", tags=["Employees"])

# Shared Employee instance (uses same Database class as the GUI)
try:
    _employee = Employee()
except Exception as e:
    raise RuntimeError(f"Database connection failed at startup: {e}")


@router.get("/", response_model=List[EmployeeResponse], summary="Get all employees")
def get_all_employees():
    """Retrieve all employees ordered by ID."""
    success, data = _employee.get_all_employees()
    if not success:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=data)

    employees = []
    for row in data:
        emp_id, name, email, phone, position, salary, hire_date = row
        employees.append(EmployeeResponse(
            emp_id=emp_id, name=name, email=email,
            phone=phone, position=position, salary=float(salary),
            hire_date=hire_date
        ))
    return employees


@router.get("/{emp_id}", response_model=EmployeeResponse, summary="Get employee by ID")
def get_employee(emp_id: int):
    """Retrieve a single employee by their ID."""
    success, data = _employee.get_employee_by_id(emp_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=data)

    emp_id_, name, email, phone, position, salary, hire_date = data
    return EmployeeResponse(
        emp_id=emp_id_, name=name, email=email,
        phone=phone, position=position, salary=float(salary),
        hire_date=hire_date
    )


@router.post("/", response_model=MessageResponse, status_code=status.HTTP_201_CREATED,
             summary="Add a new employee")
def add_employee(employee: EmployeeCreate):
    """Add a new employee to the system."""
    success, msg = _employee.add_employee(
        employee.name,
        employee.email,
        employee.phone,
        employee.position,
        employee.salary,
        employee.hire_date.strftime("%Y-%m-%d")
    )
    if not success:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=msg)
    return MessageResponse(success=True, message=msg)


@router.delete("/{emp_id}", response_model=MessageResponse, summary="Remove an employee")
def remove_employee(emp_id: int):
    """Remove an employee by their ID."""
    success, msg = _employee.remove_employee(emp_id)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=msg)
    return MessageResponse(success=True, message=msg)


@router.patch("/{emp_id}/promote", response_model=MessageResponse, summary="Promote an employee")
def promote_employee(emp_id: int, data: EmployeePromote):
    """Update an employee's position and salary."""
    success, msg = _employee.promote_employee(emp_id, data.new_position, data.new_salary)
    if not success:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=msg)
    return MessageResponse(success=True, message=msg)
