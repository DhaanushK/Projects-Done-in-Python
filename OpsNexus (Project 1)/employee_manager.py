from employee import Employee
from config import emp_file
class employeeManager:
    
    def __init__(self):
        self.employees = {}
        self.load_file()
    
    def load_file(self):
        try:
            file = open(emp_file, "r")
            lines = file.readlines()
            for line in lines:
                line = line.strip()
                if line == "":
                    continue
                emp_id,emp_name,emp_age,emp_department,emp_salary = line.split(",")
            
                employee = Employee(
                    emp_id,
                    emp_name,
                    int(emp_age),
                    emp_department,
                    float(emp_salary)
                )
                
                self.employees[emp_id] = employee
            file.close()
            
        except FileNotFoundError:
            print("Employee file not found")
    
    def save_file(self):
        file = open(emp_file, "w")
        for emp_id in self.employees:
            employee = self.employees[emp_id]
            line = f"{employee.emp_id},{employee.emp_name},{employee.emp_age},{employee.emp_department},{employee.emp_salary}"
            file.write(line + "\n")
        file.close()
   
    def add_employee(self):
        while True:
            emp_id = input("Enter Employee ID: ").strip()
            if(emp_id == ""):
                print("ID Cannot be empty")
                
            elif (emp_id) in self.employees:
                print("ID Already Exists")
                return
            else:
                break
            
        while True:
            emp_name = input("Enter Employee Name: ").strip()
            if(emp_name.strip() == ""):
                print("Name cannot be empty")
            else:
                break 
                            
        while True:
            try:
                emp_age = int(input("Enter Employee Age: "))
                if(emp_age<=0):
                    print("Age must be greater than 0")
                else:
                    break
            except ValueError:
                print("Age should be entered in numbers / Please enter a valid age")
                    
        while True:
            emp_department = input("Enter Employee Department: ").strip()
            if(emp_department.strip() == ""):
                print("Department cannot be empty")
            else:
                break
                                            
        while True:
            try:
                emp_salary = float(input("Enter Employee Salary: "))
                if(emp_salary <=0):
                    print("Salary must be greater than 0")
                else:
                    break
            except ValueError:
                print("Please enter valid salary")
            
        employee = Employee(
            emp_id,
            emp_name,
            emp_age,
            emp_department,
            emp_salary
        )
            
        self.employees[emp_id] = employee
        self.save_file()
            
        print("Employee Added Successfully\n")
        
    def view_employee(self):
        if(len(self.employees)==0):
            print("No Employee Data Exists")
            return
        print("Employee Details\n")
        for employee in self.employees.values():
            employee.display_employee()
            print()
            
    def search_employee(self):
        emp_id = input("Enter the ID to search: ").strip()
        
        if emp_id in self.employees:
            print("Employee Found\n")
            employee =self.employees[emp_id]
            employee.display_employee()
            print("Thank You\n")
        else:
            print("Employee not found\n")
            
    def update_employee(self):
        emp_id = input("Enter the Employee ID: ").strip()
        if emp_id not in self.employees:
            print("Employee not found")
            return
        employee =self.employees[emp_id]
        print("Update Information\n")
        print("1. Update Name")
        print("2. Update Age")
        print("3. Update Department")
        print("4. Update Salary")
        
        
        choice = int(input("Enter your choice: "))
        
        if(choice == 1):
            new_name = input("Enter the new Employee Name: ").strip()
            if new_name.strip()!= "":
                employee.emp_name = new_name
                self.save_file()
                print("Employee Name Updated Successfully")
            else:
                print("Name cannot be empty")
        
        elif (choice == 2):
            while True:
                try:
                    new_age = int(input("Enter the new Employee Age: "))
                    if new_age > 0:
                        employee.emp_age = new_age
                        self.save_file()
                        print("Employee Age Updated Successfully")
                        break
                    else:
                        print("Age cannot be less than 0")
                    
                    
                except ValueError:
                    print("Enter valid age")
                
        elif (choice == 3):
            new_department = input("Enter the new Employee Department: ").strip()
            if new_department.strip()!= "":
                employee.emp_department = new_department
                self.save_file()
                print("Employee Department Updated Successfully")
            else:
                print("Department cannot be empty")
                
        elif (choice == 4):
            while True:
                try:
                    new_salary = float(input("Enter the new Employee Salary: "))
                    if new_salary > 0:
                        employee.emp_salary = new_salary
                        self.save_file()
                        print("Employee Salary Updated Successfully")
                        break
                    else:
                        print("Salary cannot be less than 0")
            
                except ValueError:
                    print("Enter valid salary")
        
        else:
            print("Invalid choice")
                    
    def remove_employee(self):
        emp_id = input("Enter the Employee ID: ").strip()
        if emp_id in self.employees:
            del self.employees[emp_id]
            self.save_file()
            print("Employee Removed Successfully")
        else:
            print("Employee not found")
            
