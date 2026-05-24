students = ("John", "Jane", "Alexa", "Smith", "David")
print("Welcome to the grade checker!")
print("Here are the students in the class:")
for student in students:
    print(student)
grades = {"John": 87, "Jane": 92, "Alexa": 99, "Smith": 88, "David": 90}
average_grade = sum(grades.values()) / len(grades)
print(f"The average grade for the class is: {average_grade:.2f}")
student_name = input("Enter the name of the student to check their grade: ").strip().capitalize()
if student_name in grades:
    print(f"{student_name}'s grade is: {grades[student_name]}")
else:
    print(f"Sorry, {student_name} is not in the grade list.")
print("Highest grade in the class is: ", max(grades.values()))
print("Lowest grade in the class is: ", min(grades.values()))
print("Thank you for using the grade checker!")