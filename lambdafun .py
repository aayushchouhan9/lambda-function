
student_name = input("Enter student name: ")
student_class = input("Enter class/grade: ")

math = int(input("Enter Math marks: "))
science = int(input("Enter Science marks: "))
english = int(input("Enter English marks: "))

get_total = lambda a, b, c: a + b + c
get_average = lambda total: total / 3


get_grade = lambda avg: (
    "A" if avg >= 90 else
    "B" if avg >= 80 else
    "C" if avg >= 70 else
    "D" if avg >= 60 else
    "F"
)


total_marks = get_total(math, science, english)
average_marks = get_average(total_marks)
grade = get_grade(average_marks)

print("\n----- Student Report -----")
print("Name        :", student_name)
print("Class       :", student_class)
print("Total Marks :", total_marks)
print("Average     :", average_marks)
print("Grade       :", grade)
