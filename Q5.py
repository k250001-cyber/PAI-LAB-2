employees = {
    "E101": {"name": "Ali", "dept": "IT", "salary": 85000},
    "E102": {"name": "Sara", "dept": "HR", "salary": 75000}
}

employees["E103"] = {"name": "Ahmed", "dept": "Finance", "salary": 90000}

print("Search E101:", employees.get("E101"))

employees["E101"]["salary"] = 90000

del employees["E102"]

print("Updated Employees:", employees)