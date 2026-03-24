from pydantic import BaseModel, EmailStr, Field
from datetime import date
from typing import Optional


class EmployeeCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: EmailStr
    phone: str = Field(..., max_length=15)
    position: str = Field(..., min_length=1, max_length=100)
    salary: float = Field(..., gt=0)
    hire_date: date

    model_config = {"json_schema_extra": {
        "example": {
            "name": "John Doe",
            "email": "john@example.com",
            "phone": "9876543210",
            "position": "Software Engineer",
            "salary": 75000.00,
            "hire_date": "2024-01-15"
        }
    }}


class EmployeePromote(BaseModel):
    new_position: str = Field(..., min_length=1, max_length=100)
    new_salary: float = Field(..., gt=0)

    model_config = {"json_schema_extra": {
        "example": {
            "new_position": "Senior Software Engineer",
            "new_salary": 95000.00
        }
    }}


class EmployeeResponse(BaseModel):
    emp_id: int
    name: str
    email: str
    phone: Optional[str]
    position: str
    salary: float
    hire_date: date

    model_config = {"from_attributes": True}


class MessageResponse(BaseModel):
    success: bool
    message: str
