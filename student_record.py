students = []

def calculate_average(scores):
    total = 0
    for score in scores:
        total += score
    return total / len(scores)

def find_student_by_id(student_id):
    for student in students:
        if student["id"] == student_id:
            return student
    return None

def add_student():
    name = input("Student name: ").strip()
    if name == "":
        print("Error: Name cannot be empty.")
        return
    try:
        student_id = int(input("Student ID: ").strip())
    except ValueError:
        print("Error: Student ID must be a number.")
        return
    if find_student_by_id(student_id) is not None:
        print(f"Error: A student with ID {student_id} already exists.")
        return
    try:
        num_scores = int(input("How many scores? "))
        if num_scores <= 0:
            print("Error: Number of scores must be greater than 0.")
            return
    except ValueError:
        print("Error: Please enter a valid number.")
        return
    scores = []
    for i in range(1, num_scores + 1):
        try:
            score = float(input(f"Enter score {i}: "))
            scores.append(score)
        except ValueError:
            print(f"Error: Score {i} is invalid. Student was not added.")
            return
    student = {
        "name": name,
        "id": student_id,
        "scores": scores
    }
    students.append(student)
    print(f'Student "{name}" added successfully.')

def display_all_students():
    if len(students) == 0:
        print("No student records found. Add a student to get started.")
        return
    print("--------------------------------------------------")
    print("Name\tID\tScores\tAverage")
    print("--------------------------------------------------")
    for student in students:
        name = student["name"]
        s_id = student["id"]
        scores_str = ""
        for score in student["scores"]:
            scores_str += str(score) + ", "
        scores_str = scores_str[:-2]
        avg = calculate_average(student["scores"])
        print(f"{name}\t{s_id}\t{scores_str}\t{avg:.2f}")
    print("--------------------------------------------------")

def get_student_average():
    try:
        student_id = int(input("Enter student ID: ").strip())
    except ValueError:
        print("Error: Student ID must be a number.")
        return
    student = find_student_by_id(student_id)
    if student is None:
        print(f"Error: No student found with ID {student_id}.")
        return
    average = calculate_average(student["scores"])
    print(f"{student['name']}'s average score: {average:.2f}")

def show_menu():
    print()
    print("================================")
    print("   STUDENT RECORD SYSTEM MENU")
    print("================================")
    print("1. Add student")
    print("2. Display all students")
    print("3. Calculate average score")
    print("4. Quit")

while True:
    show_menu()
    choice = input("Enter your choice (1-4): ").strip()
    if choice == "1":
        add_student()
    elif choice == "2":
        display_all_students()
    elif choice == "3":
        get_student_average()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please enter a number between 1 and 4.")
