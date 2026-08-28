students_data = {
    "Ali": [85, 90, 88],
    "Sara": [92, 95, 98],
    "Ahmed": [70, 65, 72]
}

threshold = 80

highest_score = 0
top_student = ""
passed_students = []

for name, marks in students_data.items():
    avg = sum(marks) / len(marks)
    print(name, "Average:", avg)
    
    if avg > highest_score:
        highest_score = avg
        top_student = name
        
    if avg > threshold:
        passed_students.append(name)

print("Top Student:", top_student)
print("Students above threshold:", passed_students)