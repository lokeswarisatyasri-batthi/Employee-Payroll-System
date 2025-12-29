class EmployeePayroll:
    def __init__(self):
        self.emp_file = "employees.txt"
        self.payroll_file = "payroll.txt"

    def add_employee(self):
        emp_id = input("Enter Employee ID: ")
        name = input("Enter Name: ")
        designation = input("Enter Designation: ")
        basic_salary = float(input("Enter Basic Salary: "))

        with open(self.emp_file, "a") as f:
            f.write(f"{emp_id},{name},{designation},{basic_salary}\n")

        print("✅ Employee Added Successfully\n")

    def calculate_salary(self):
        emp_id = input("Enter Employee ID: ")
        month = input("Enter Month: ")

        found = False
        with open(self.emp_file, "r") as f:
            for line in f:
                eid, name, desig, basic = line.strip().split(",")
                if eid == emp_id:
                    basic = float(basic)
                    hra = basic * 0.20
                    da = basic * 0.10
                    pf = basic * 0.12
                    tax = basic * 0.05

                    gross = basic + hra + da
                    net = gross - (pf + tax)

                    with open(self.payroll_file, "a") as pf_file:
                        pf_file.write(
                            f"{emp_id},{name},{month},{basic},{hra},{da},{pf},{tax},{net}\n"
                        )

                    print("\n💰 Salary Generated")
                    print(f"Employee: {name}")
                    print(f"Month: {month}")
                    print(f"Net Salary: ₹{net:.2f}\n")
                    found = True
                    break

        if not found:
            print("❌ Employee Not Found\n")

    def view_employees(self):
        print("\n--- Employee List ---")
        try:
            with open(self.emp_file, "r") as f:
                for line in f:
                    eid, name, desig, basic = line.strip().split(",")
                    print(f"ID: {eid}, Name: {name}, Designation: {desig}, Basic: ₹{basic}")
        except FileNotFoundError:
            print("No employees found")

    def view_payroll(self):
        print("\n--- Payroll Records ---")
        try:
            with open(self.payroll_file, "r") as f:
                for line in f:
                    eid, name, month, basic, hra, da, pf, tax, net = line.strip().split(",")
                    print(
                        f"ID:{eid}, Name:{name}, Month:{month}, Net Salary:₹{net}"
                    )
        except FileNotFoundError:
            print("No payroll records found")


# -------- Main Program --------
ep = EmployeePayroll()

while True:
    print("\n===== Employee Payroll System =====")
    print("1. Add Employee")
    print("2. Calculate Salary")
    print("3. View Employees")
    print("4. View Payroll")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        ep.add_employee()
    elif choice == "2":
        ep.calculate_salary()
    elif choice == "3":
        ep.view_employees()
    elif choice == "4":
        ep.view_payroll()
    elif choice == "5":
        print("Thank you 💼")
        break
    else:
        print("Invalid choice")
