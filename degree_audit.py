from student_record import student_record  


STATUS_LABELS = {
    "completed": "Completed",
    "in_progress": "In Progress",
    "not_started": "Not Started",
}

#For allowing different upper/lower case text
def normalize(text):
    return text.strip().lower()

#Enter my name
def identify_student():
    
    while True:
        entered = input("Enter student name (or type 'quit' to exit): ")
        if normalize(entered) == "quit":
            return False
        if normalize(entered) == normalize(student_record["name"]):
            print(f"\nWelcome, {student_record['name']}!")
            print(f"Program: {student_record['program']}")
            return True
        print("Student not found. Please try again.")


def print_course(code, course):
    
    status = STATUS_LABELS[course["status"]]
    print(f"{code:<10} {course['title']:<32} {course['credits']:>2} credits   {status}")

#Shows course status
def show_courses(status=None):
    
    found = False
    print()
    for code, course in student_record["courses"].items():
        if status is None or course["status"] == status:
            print_course(code, course)
            found = True
    if not found:
        print("No courses in this category.")

#Shows credit
def credits_for(status=None):
    
    total = 0
    for course in student_record["courses"].values():
        if status is None or course["status"] == status:
            total += course["credits"]
    return total

#Shows progress
def show_progress():
    
    total = credits_for()
    completed = credits_for("completed")
    in_progress = credits_for("in_progress")
    not_started = credits_for("not_started")
    percent = (completed / total * 100) if total > 0 else 0.0

    print("\n--- Degree Progress ---")
    print(f"Total required credits: {total}")
    print(f"Completed credits:      {completed}")
    print(f"Credits in progress:    {in_progress}")
    print(f"Credits not started:    {not_started}")
    print(f"Completion percentage:  {percent:.2f}%")

#Course search
def search_course():
    
    entered = normalize(input("Enter full course code (e.g., EET 3210): "))
    for code, course in student_record["courses"].items():
        if normalize(code) == entered:
            print()
            print_course(code, course)
            print(f"Status: {STATUS_LABELS[course['status']]}")
            return
    print("Course not found in your degree plan.")

#Show menu options
def show_menu():
    print("\n===== Degree Audit Menu =====")
    print("1. View degree progress")
    print("2. View completed courses")
    print("3. View courses in progress")
    print("4. View courses not yet started")
    print("5. View all courses")
    print("6. Search for a course")
    print("7. Exit")

#Menu options
def run_menu():
    
    while True:
        show_menu()
        choice = input("Choose an option (1-7): ").strip()
        if choice == "1":
            show_progress()
        elif choice == "2":
            show_courses("completed")
        elif choice == "3":
            show_courses("in_progress")
        elif choice == "4":
            show_courses("not_started")
        elif choice == "5":
            show_courses()
        elif choice == "6":
            search_course()
        elif choice == "7":
            print("Bye Bye")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 7.")

#Part that shows option menu or quits
def main():
    if identify_student():  
        run_menu()
    else:
        print("Bye Bye")


if __name__ == "__main__":
    main()
