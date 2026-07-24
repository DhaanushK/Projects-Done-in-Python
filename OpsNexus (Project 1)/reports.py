class Reports:
    def __init__(self,employees):
        self.employees = employees

    def total_employees(self):
        print(f"Total Employees :{len(self.employees)}")
        
    def highest_salary(self):
        if(len(self.employees) == 0):
            print("No Employees found")
            return
        highest_employee = None
        
        for employee in self.employees.values():
            if (highest_employee is None):
                highest_employee = employee
            
            elif (employee.emp_salary > highest_employee.emp_salary):
                highest_employee = employee
            
        print("\n Employee with Highest Salary:")
        highest_employee.display_employee()
        
    def lowest_salary(self):
        if len(self.employees) == 0:
            print("No Employee Data Exists")
            return

        lowest_employee = None

        for employee in self.employees.values():
            if lowest_employee is None:
                lowest_employee = employee
            elif employee.emp_salary < lowest_employee.emp_salary:
                lowest_employee = employee
                
        print("\nLowest Salary Employee")
        lowest_employee.display_employee()
    
    def average_salary(self):
        if len(self.employees) == 0:
            print("No Employee Data Exists")
            return
        total_salary = 0

        for employee in self.employees.values():
            total_salary += employee.emp_salary
        
        average = total_salary / len(self.employees)
        print(f"Average Salary : {average:.2f}")
        
    def employees_by_department(self):
        if len(self.employees) == 0:
            print("No Employee Data Exists")
            return

        department_count = {}

        for employee in self.employees.values():
            department = employee.emp_department
            if department in department_count:
                department_count[department] += 1
            else:
                department_count[department] = 1

        print("\nEmployees by Department\n")

        for department, count in department_count.items():
            print(f"{department} : {count}")