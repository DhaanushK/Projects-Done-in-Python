from employee_manager import employeeManager
from utils import print_line, print_head, pause
from reports import Reports 
manager = employeeManager()
reports = Reports(manager.employees)
def menu():
    while True:
        print_head("Welcome to OpsNexus System\n")
        print("1. Add Employee")
        print("2. View Employee")
        print("3. Search Employee")
        print("4. Update Employee")
        print("5. Remove Employee")
        print("6. Reports")
        print("7. Exit")
        
        try: 
            choice = int(input("\nEnter your choice to proceed: "))
        
        except ValueError:
            print("Enter valid choice")
            continue
        if choice == 1:
            manager.add_employee()
            pause()
        elif choice == 2:
            manager.view_employee()
            pause()
        elif choice == 3:
            manager.search_employee()
            pause()
        elif choice == 4:
            manager.update_employee()
            pause()
        elif choice == 5:
            manager.remove_employee()
            pause()
        elif choice == 6:
            while True:
                print("\nReports")
                print("1. Total Employees")
                print("2. Highest Salary")
                print("3. Lowest Salary")
                print("4. Average Salary")
                print("5. Employee count by Department")
                print("6. Back")
                
                choice = int(input("Enter your choice: "))
                
                if choice == 1:
                    reports.total_employees()
                elif choice == 2:
                    reports.highest_salary()
                elif choice == 3:
                    reports.lowest_salary()
                elif choice == 4:
                    reports.average_salary()
                elif choice == 5: 
                    reports.employees_by_department()
                elif choice == 6:
                    break
                else:
                    print("Invalid choice")
        else:
            print("invalid choice")

menu()
        