def calculate_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
def display_student():
    name="vijay"
    roll_no=10
    print("Student Name:",name)
    print("Roll Number:",roll_no)
display_student()
print("Grade:",calculate_grade(int(input("enter marks\t"))))
