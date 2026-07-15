# Employee Management System (EMS)
# A simplified system to manage employee data using Python

# Step 1 - Initialize the employee database with sample data
employees = {
    101: {'name': 'Satya', 'age': 27, 'department': 'HR', 'salary': 50000},
    102: {'name': 'Priya', 'age': 25, 'department': 'IT', 'salary': 60000},
    103: {'name': 'Rajesh', 'age': 30, 'department': 'Finance', 'salary': 55000}
}


# Step 2 - Function to display the main menu
def main_menu():
    """Displays the main menu and handles user choices"""
    while True:
        print("\n" + "="*50)
        print("       EMPLOYEE MANAGEMENT SYSTEM (EMS)")
        print("="*50)
        print("\n1. Add Employee")
        print("2. View All Employees")
        print("3. Search for Employee")
        print("4. Exit")
        print("\n" + "-"*50)
        
        choice = input("Enter your choice (1-4): ").strip()
        
        if choice == '1':
            add_employee()
        elif choice == '2':
            view_employees()
        elif choice == '3':
            search_employee()
        elif choice == '4':
            print("\nThank you for using EMS! Goodbye! 👋")
            break
        else:
            print("\n❌ Invalid choice! Please enter 1, 2, 3, or 4.")


# Step 3 - Function to add a new employee
def add_employee():
    """Adds a new employee to the system"""
    print("\n" + "="*50)
    print("        ADD NEW EMPLOYEE")
    print("="*50)
    
    # Get Employee ID and validate uniqueness
    while True:
        try:
            emp_id = int(input("\nEnter Employee ID: ").strip())
            
            # Check if ID already exists
            if emp_id in employees:
                print(f"❌ Employee ID {emp_id} already exists! Please enter a different ID.")
                continue
            
            break
        except ValueError:
            print("❌ Invalid input! Employee ID must be a number.")
    
    # Get other employee details
    try:
        name = input("Enter Employee Name: ").strip()
        if not name:
            print("❌ Name cannot be empty!")
            return
        
        age = int(input("Enter Employee Age: ").strip())
        if age <= 0 or age > 100:
            print("❌ Please enter a valid age!")
            return
        
        department = input("Enter Employee Department: ").strip()
        if not department:
            print("❌ Department cannot be empty!")
            return
        
        salary = float(input("Enter Employee Salary: ").strip())
        if salary < 0:
            print("❌ Salary cannot be negative!")
            return
        
        # Store employee data in dictionary
        employees[emp_id] = {
            'name': name,
            'age': age,
            'department': department,
            'salary': salary
        }
        
        print(f"\n✅ Employee {name} (ID: {emp_id}) added successfully!")
    
    except ValueError:
        print("❌ Invalid input! Please enter correct data types.")


# Step 4 - Function to view all employees
def view_employees():
    """Displays all employees in a table-like format"""
    print("\n" + "="*50)
    print("        ALL EMPLOYEES")
    print("="*50)
    
    if not employees:
        print("\n⚠️  No employees available.")
        return
    
    # Print table header
    print("\n{:<8} {:<15} {:<6} {:<15} {:<12}".format(
        "Emp ID", "Name", "Age", "Department", "Salary"
    ))
    print("-" * 60)
    
    # Print employee data
    for emp_id, details in employees.items():
        print("{:<8} {:<15} {:<6} {:<15} {:<12}".format(
            emp_id,
            details['name'],
            details['age'],
            details['department'],
            f"₹{details['salary']:,.0f}"
        ))
    
    print("-" * 60)
    print(f"Total Employees: {len(employees)}")


# Step 5 - Function to search for an employee
def search_employee():
    """Searches for an employee by ID"""
    print("\n" + "="*50)
    print("        SEARCH EMPLOYEE")
    print("="*50)
    
    try:
        emp_id = int(input("\nEnter Employee ID to search: ").strip())
        
        if emp_id in employees:
            employee = employees[emp_id]
            print("\n✅ Employee Found!")
            print("-" * 40)
            print(f"Employee ID    : {emp_id}")
            print(f"Name           : {employee['name']}")
            print(f"Age            : {employee['age']}")
            print(f"Department     : {employee['department']}")
            print(f"Salary         : ₹{employee['salary']:,.0f}")
            print("-" * 40)
        else:
            print(f"\n❌ Employee not found.")
    
    except ValueError:
        print("❌ Invalid input! Employee ID must be a number.")


# Step 6 - Main program entry point
if __name__ == "__main__":
    print("\n🎉 Welcome to Employee Management System!")
    main_menu()
