from fastapi import FastAPI, HTTPException, Response, status
from pydantic import BaseModel, Field

app = FastAPI()


@app.get("/")
def home():
    return {"message": "Employee API"}


@app.get("/employees")
def get_employees():
    return {
        "employees": [
            {"id": 1, "name": "John"},
            {"id": 2, "name": "Sara"}
        ]
    }

# path parameter 
@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):
    return {
        "employee_id": employee_id
    }


# query parameter
# category is the query parameter name
@app.get("/products")
def get_products(category: str):
    return {
        "category": category
    }


class Product(BaseModel):
    name: str
    price: float


@app.post("/products")
def create_product(product: Product):
    return {
        "message": "Product created",
        "product": product
    }


class Employee(BaseModel):
    name: str
    age: int = Field(gt=18, lt=100)
    salary: float = Field(gt=0)
    department: str


employees = {}


@app.post(
    "/employees",
    status_code=status.HTTP_201_CREATED
)
def create_employee(employee: Employee):

    employee_id = max(employees.keys(), default=0) + 1
    employees[employee_id] = employee

    return {
        "id": employee_id,
        "employee": employee
    }


@app.get("/employees")
def get_all_employees():
    return employees


@app.get("/employees/{employee_id}")
def get_employee(employee_id: int):

    if employee_id not in employees:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    return {
        "id": employee_id,
        "employee": employees[employee_id]
    }


@app.put("/employees/{employee_id}")
def update_employee(
    employee_id: int,
    employee: Employee
):

    if employee_id not in employees:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    employees[employee_id] = employee

    return {
        "id": employee_id,
        "employee": employee
    }


@app.delete(
    "/employees/{employee_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
def delete_employee(employee_id: int):

    if employee_id not in employees:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Employee not found"
        )

    del employees[employee_id]

    return Response(status_code=status.HTTP_204_NO_CONTENT)