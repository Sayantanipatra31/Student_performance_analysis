# Student Performance Analysis with User Input

subjects = ["Math", "Science", "English"]

def clean_marks(mark):
    if mark < 0 or mark > 100:
        return 0
    return mark

def calculate_average(student):
    total = 0
    for subject in subjects:
        total += clean_marks(student[subject])
    return total / len(subjects)

def get_students_from_user():
    students = []
    num_students = int(input("Enter number of students: "))

    for i in range(num_students):
        print(f"\nEnter details for student {i+1}")
        student = {}

        student["name"] = input("Enter student name: ")

        for subject in subjects:
            student[subject] = int(input(f"Enter marks for {subject}: "))

        students.append(student)

    return students