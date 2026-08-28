course_a = {"S101", "S102", "S103", "S104"}
course_b = {"S103", "S104", "S105", "S106"}

both = course_a & course_b
only_a = course_a - course_b
only_b = course_b - course_a
all_students = course_a | course_b

print("In both courses:", both)
print("Only in Course A:", only_a)
print("Only in Course B:", only_b)
print("All students:", all_students)