from student import add_student, cal_grade

student = add_student(
    name ="vivek",
    marks = 96,
    roll= "101"
     
)

grade = cal_grade(student['marks'])
print("SMS")
print("Student ",student['name'])
print(grade)