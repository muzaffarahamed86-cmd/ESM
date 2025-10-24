# HR Salary Manager with Employee IDs
# Add, Remove, and Analyze Employee Salaries using Employee ID

def generate_emp_id(employees):
    """Generate next employee ID like 001, 002, 003..."""
    if not employees:
        return "001"
    else:
        last_id = max(int(emp_id) for emp_id in employees.keys())
        return str(last_id + 1).zfill(3)


def add_employee(employees):
    """Add a new employee with auto-generated ID"""
    name = input("Enter employee name: ").strip()
    try:
        salary = float(input(f"Enter salary for {name}: "))
        emp_id = generate_emp_id(employees)
        employees[emp_id] = {"name": name, "salary": salary}
        print(f"Employee added successfully! ID: {emp_id} | {name} | ₹{salary:.2f}")
    except ValueError:
        print("Invalid salary. Please enter a numeric value.")


def remove_employee(employees):
    """Remove an employee by their ID"""
    emp_id = input("Enter Employee ID to remove: ").strip()
    if emp_id in employees:
        removed_emp = employees.pop(emp_id)
        print(f"Employee {removed_emp['name']} (ID: {emp_id}) has been removed.")
    else:
        print("Invalid Employee ID. Please try again.")


def display_all(employees):
    """Display all employees and their salaries"""
    if not employees:
        print("No employee records found.")
    else:
        print("\n--- Employee Salary Details ---")
        print(f"{'ID':<5} {'Name':<20} {'Salary (₹)':>10}")
        print("-" * 40)
        for emp_id, details in employees.items():
            print(f"{emp_id:<5} {details['name']:<20} {details['salary']:>10.2f}")


def average_salary(employees):
    """Calculate and display average salary"""
    if not employees:
        print("No data to calculate average salary.")
        return 0
    avg = sum(e["salary"] for e in employees.values()) / len(employees)
    print(f"\nAverage Salary: ₹{avg:.2f}")
    return avg


def highest_paid(employees):
    """Find and display ALL employees with the highest salary"""
    if not employees:
        print("No data available.")
        return

    # Step 1: Find the highest salary
    highest_salary = max(e["salary"] for e in employees.values())

    # Step 2: Get all employees with that salary
    top_employees = {emp_id: e for emp_id, e in employees.items() if e["salary"] == highest_salary}

    print(f"\nHighest Salary: ₹{highest_salary:.2f}")
    print("Employee(s) with highest pay:")
    print(f"{'ID':<5} {'Name':<20} {'Salary (₹)':>10}")
    print("-" * 40)
    for emp_id, emp in top_employees.items():
        print(f"{emp_id:<5} {emp['name']:<20} {emp['salary']:>10.2f}")


def above_average(employees, avg):
    """Display employees earning above the average salary"""
    if not employees:
        print("No data available.")
        return
    print("\nEmployees earning above average salary:")
    found = False
    for emp_id, details in employees.items():
        if details["salary"] > avg:
            print(f"{emp_id}: {details['name']} → ₹{details['salary']:.2f}")
            found = True
    if not found:
        print("No employees earn above average salary.")


def main():
    employees = {}
    while True:
        print("\n===== HR SALARY MANAGER =====")
        print("1. Add Employee")
        print("2. Remove Employee (By ID)")
        print("3. Display All Employees")
        print("4. Calculate Average Salary")
        print("5. Find Highest Paid Employee(s)")
        print("6. Employees Above Average Salary")
        print("7. Exit")
        
        choice = input("Enter your choice (1-7): ").strip()
        
        if choice == '1':
            add_employee(employees)
        elif choice == '2':
            remove_employee(employees)
        elif choice == '3':
            display_all(employees)
        elif choice == '4':
            avg = average_salary(employees)
        elif choice == '5':
            highest_paid(employees)
        elif choice == '6':
            avg = sum(e["salary"] for e in employees.values()) / len(employees) if employees else 0
            above_average(employees, avg)
        elif choice == '7':
            print("Exiting HR Salary Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 7.")


# Run the program
if __name__ == "__main__":
    main()
