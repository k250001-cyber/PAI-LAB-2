employees = [
    ("E101", "Ali", "IT", 85000),
    ("E102", "Sara", "HR", 75000),
    ("E103", "Ahmed", "IT", 95000),
    ("E104", "Zain", "Finance", 90000)
]

it_staff = []
total_salary = 0
highest_paid = employees[0]

for emp in employees:
    if emp[2] == "IT":
        it_staff.append(emp[1])
        
    total_salary += emp[3]
    
    if emp[3] > highest_paid[3]:
        highest_paid = emp

print("IT Employees:", it_staff)
print("Average Salary:", total_salary / len(employees))
print("Highest Paid:", highest_paid[1])

dept_counts = {}
for emp in employees:
    dept = emp[2]
    dept_counts[dept] = dept_counts.get(dept, 0) + 1

print("Departments:", list(dept_counts.keys()))
print("Employee count per dept:", dept_counts)

emp_lookup = {}
for emp in employees:
    emp_lookup[emp[0]] = emp

print("Lookup E103:", emp_lookup["E103"])