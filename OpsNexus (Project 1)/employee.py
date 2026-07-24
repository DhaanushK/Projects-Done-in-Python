class Employee:
    def __init__(self, emp_id, emp_name, emp_age, emp_department, emp_salary):
        
        self.emp_id = emp_id
        self.emp_name = emp_name
        self.emp_age = emp_age
        self.emp_department = emp_department
        self.emp_salary = emp_salary
        
    def display_employee(self):
        print(f"Employee ID : {self.emp_id}")
        print(f"Employee Name: {self.emp_name}")
        print(f"Employee Age: {self.emp_age}")
        print(f"Employee Department: {self.emp_department}")
        print(f"Employee Salary: {self.emp_salary}\n")

        
    