# Student Result Management Terminal System (SRMTS)

def input_student_data():
    name = input("Enter student name: ")
    student_id = input("Enter student ID: ")
    
    scores = []
    
    for i in range(3):
        while True:
            try:
                score = float(input(f"Enter score {i+1} (0-100): "))
                
                if 0 <= score <= 100:
                    scores.append(score)
                    break
                else:
                    print("Invalid score! Please enter between 0 and 100.")
            
            except ValueError:
                print("Invalid input! Please enter a numeric value.")
    
    return name, student_id, scores


def calculate_results(scores):
    total = sum(scores)
    average = total / len(scores)
    return total, average


def assign_grade(average):
    if average >= 70:
        return "A"
    elif average >= 60:
        return "B"
    elif average >= 50:
        return "C"
    elif average >= 40:
        return "D"
    else:
        return "F"


def display_results(name, student_id, total, average, grade):
    print("\n--- Student Result ---")
    print(f"Name: {name}")
    print(f"ID: {student_id}")
    print(f"Total Score: {total}")
    print(f"Average Score: {average:.2f}")
    print(f"Grade: {grade}")
    print("----------------------\n")


def main():
    while True:
        name, student_id, scores = input_student_data()
        total, average = calculate_results(scores)
        grade = assign_grade(average)
        
        display_results(name, student_id, total, average, grade)
        
        choice = input("Do you want to enter another student? (yes/no): ").lower()
        if choice != "yes":
            print("Exiting system... Goodbye!")
            break


main()