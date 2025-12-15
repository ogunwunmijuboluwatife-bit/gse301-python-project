"""
GSE301 Data Science: Python Fundamentals
Student Academic Performance Analysis System
Author: [Your Name]
Matric: [Your Matric Number]
"""

import sys

# ============================================================================
# PART 1: DATA COLLECTION AND STORAGE
# ============================================================================

# Task 1.1: Variable Declaration and Data Types (Sample for one student)
student_name = "Ogunwunmiju Boluwatife Samuel"
matric_number = "24/30GT047"
age = 21
cgpa = 4.1
is_active = True
courses_registered = ["sta 335", "Sta 363", "Sta 341"]
grades = {"Sta 335": "A", "Sta 363": "B", "Sta 341": "A"}

# Task 1.2: Data Structures in Action
# List of student names
student_names = ["Osas Osaigbovo", "Bayero Duncan", "Oydedele Favor", "Samad Opeyemi", "Bello Daniel"]

# Dictionary for each student's full profile
students = {
    "Osas Osaigbovo": {
        "matric": "22/56EG086",
        "age": 22,
        "cgpa": 3.8,
        "is_active": True,
        "courses": ["Sta 335", "Sta 363", "Sta 341"],
        "grades": {"Sta 335": "C", "sta 363": "B", "Sta 341": "D"}
    },
    "Bayero Duncan": {
        "matric": "22/56EG013",
        "age": 22,
        "cgpa": 3.45,
        "is_active": True,
        "courses": ["Sta 310", "Sta 301", "Sta 341"],
        "grades": {"Sta 310": "B", "Sta 301": "C", "Sta 341": "B"}
    },
    "Oyedele Favor": {
        "matric": "22/56EG040",
        "age": 20,
        "cgpa": 2.40,
        "is_active": True,
        "courses": ["Gns 311", "Sta 322", "Sta 356"],
        "grades": {"Gns 311": "D", "Sta 322": "C", "Sta 356": "B"}
    },
    "Samad Opeyemi": {
        "matric": "24/56EG153",
        "age": 23,
        "cgpa": 3.90,
        "is_active": False,
        "courses": ["Sta 356", "Gns 301", "Sta 341"],
        "grades": {"Sta 356": "A", "Gns 301": "B", "Sta 341": "A"}
    },
    "Bello Daniel": {
        "matric": "22/46EG100",
        "age": 19,
        "cgpa": 4.50,
        "is_active": True,
        "courses": ["Sta 333", "Sta 331", "Sta 301"],
        "grades": {"Sta 333": "A", "Sta 331": "A", "Sta 301": "B"}
    }
}

# Set to store unique courses offered in the department
unique_courses = set()
for student in students.values():
    unique_courses.update(student["courses"])

# Tuple for fixed department information
department_info = ("Department of Statistics", "Faculty of Physical Sciences", 2025)

# ============================================================================
# PART 2: DATA PROCESSING AND LOGIC
# ============================================================================

# Task 2.1: Conditional Statements for Grading
def score_to_grade(score):
    """
    Convert score (0-100) to letter grade using IF-ELIF-ELSE
    """
    if score >= 70:
        grade = "A"
    elif score >= 60:
        grade = "B"
    elif score >= 50:
        grade = "C"
    elif score >= 45:
        grade = "D"
    elif score >= 40:
        grade = "E"
    else:
        grade = "F"
    return grade

def grade_feedback(grade):
    """
    Provide feedback based on grade using MATCH CASE
    """
    match grade:
        case "A":
            return "Excellent! Keep up the good work!"
        case "B":
            return "Good job! You're doing well."
        case "C":
            return "Satisfactory. Room for improvement."
        case "D":
            return "You passed, but need to work harder."
        case "E":
            return "Barely passed. Consider seeking help."
        case "F":
            return "Failed. Please retake the course."
        case _:
            return "Invalid grade"

# Task 2.2: Type Conversion and Validation
def validate_input():
    """
    Validate age and CGPA input with type conversion and error handling
    """
    while True:
        try:
            # Get input as strings
            age_str = input("22: ").strip()
            cgpa_str = input("3.55: ").strip()
            
            # Convert to appropriate types
            age_int = int(age_str)
            cgpa_float = float(cgpa_str)
            
            # Validate ranges
            if 16 <= age_int <= 40 and 0.0 <= cgpa_float <= 5.0:
                return age_int, cgpa_float
            else:
                print("Error: Age must be between 16-40 and CGPA between 0.0-5.0")
        except ValueError:
            print("Error: Please enter valid numbers. Age should be integer, CGPA should be float.")
        except Exception as e:
            print(f"Unexpected error: {e}")

# ============================================================================
# PART 3: ANALYSIS AND REPORTING
# ============================================================================

# Task 3.1: List Operations and Slicing
def demonstrate_slicing():
    """
    Demonstrate list slicing operations
    """
    # Given list of 10 assignment scores
    assignment_scores = [85, 92, 78, 90, 88, 76, 95, 89, 82, 91]
    
    print("\n--- List Slicing Demonstrations ---")
    
    # Extract top 3 scores using slicing
    top_3_scores = assignment_scores[:3]
    print(f"Top 3 scores: {top_3_scores}")
    
    # Extract last 5 scores using negative indexing
    last_5_scores = assignment_scores[-5:]
    print(f"Last 5 scores: {last_5_scores}")
    
    # Extract every other score using step slicing
    every_other = assignment_scores[::2]
    print(f"Every other score: {every_other}")
    
    return assignment_scores

# Task 3.2: Set Operations
def demonstrate_set_operations():
    """
    Demonstrate set operations
    """
    # Sample sets (using student names)
    set_pass = {"Rasheed Fatia", "Yusuf Adeoye", "Nimah Nina", "Timi Abidoye"}
    set_merit = {"Rasheed Fatia", "Nimah Nina", "Yusuf Adeoye"}
    
    print("\n--- Set Operations Demonstrations ---")
    
    # Intersection: Students who passed AND have merit
    passed_and_merit = set_pass.intersection(set_merit)
    print(f"Students who passed AND have merit: {passed_and_merit}")
    
    # Union: All distinct students in both sets
    all_students = set_pass.union(set_merit)
    print(f"All students (union): {all_students}")
    
    # Difference: Students who passed but do NOT have merit
    passed_no_merit = set_pass.difference(set_merit)
    print(f"Students who passed but NO merit: {passed_no_merit}")

# ============================================================================
# PART 4: INTERACTIVE MENU SYSTEM
# ============================================================================

# Task 4.2: Eligibility Checker
def check_graduation_eligibility(Ogunwunmiju_Boluwatife):
    """
    Check if a student is eligible for graduation
    Returns: (is_eligible, message)
    """
    if Ogunwunmiju_Boluwatife not in students:
        return False, f"Student '{Ogunwunmiju_Boluwatife}' not found in records."
    
    student = students[Ogunwunmiju_Boluwatife]
    
    # Eligibility criteria using logical operators
    cgpa_eligible = student["cgpa"] >= 2.5
    no_outstanding = len(student["courses"]) == 0  # Assuming no outstanding if no courses
    active_eligible = student["is_active"]
    
    is_eligible = cgpa_eligible and no_outstanding and active_eligible
    
    message = f"""
Checking eligibility...
Matric Number: {student['matric']}
CGPA: {student['cgpa']}
Outstanding Courses: {0 if no_outstanding else 'Some'}
Active Status: {student['is_active']}

Eligibility Result:
{Ogunwunmiju_Boluwatife} is {'ELIGIBLE' if is_eligible else 'NOT ELIGIBLE'} for graduation.
"""
    
    return is_eligible, message

def find_top_performer():
    """
    Find and return the student with the highest CGPA
    """
    if not students:
        return None, "No students in records."
    
    top_student = None
    top_cgpa = -1
    
    for name, data in students.items():
        if data["cgpa"] > top_cgpa:
            top_cgpa = data["cgpa"]
            top_student = name
    
    student_data = students[top_student]
    return top_student, student_data

def add_new_student():
    """
    Add a new student to the system
    """
    print("\n" + "="*50)
    print("ADD NEW STUDENT")
    print("="*50)
    
    try:
        name = input("Kolawole David: ").strip()
        if name in students:
            print("Error: Student already exists!")
            return
        
        matric = input("22/30GT047: ").strip()
        
        # Get and validate age
        while True:
            try:
                age = int(input("25: ").strip())
                if 16 <= age <= 40:
                    break
                else:
                    print("Age must be between 16 and 40.")
            except ValueError:
                print("Please enter a valid integer for age.")
        
        # Get and validate CGPA
        while True:
            try:
                cgpa = float(input("3.5: ").strip())
                if 0.0 <= cgpa <= 5.0:
                    break
                else:
                    print("CGPA must be between 0.0 and 5.0")
            except ValueError:
                print("Please enter a valid number for CGPA.")
        
        # Get active status
        active_input = input("Is the student active (yes/no): ").strip().lower()
        is_active = active_input in ['yes', 'y', 'true']
        
        # Get courses
        courses_input = input("Enter courses (comma separated): ").strip()
        courses = [course.strip() for course in courses_input.split(',') if course.strip()]
        
        # Initialize with empty grades
        grades = {course: "Not Graded" for course in courses}
        
        # Add to students dictionary
        students[name] = {
            "matric": matric,
            "age": age,
            "cgpa": cgpa,
            "is_active": is_active,
            "courses": courses,
            "grades": grades
        }
        
        # Update unique courses set
        unique_courses.update(courses)
        
        print(f"\n✓ Student '{name}' added successfully!")
        
    except Exception as e:
        print(f"Error adding student: {e}")

# Task 4.1: Build a Console Menu
def display_menu():
    """
    Display the main menu
    """
    print("\n" + "="*50)
    print("STUDENT ACADEMIC PERFORMANCE SYSTEM")
    print("="*50)
    print("\nMenu Options:")
    print("1. View all students")
    print("2. Add new student")
    print("3. Check eligibility for graduation")
    print("4. Find top performer")
    print("5. Demonstrate slicing and sets")
    print("6. Test grade conversion")
    print("7. Validate input")
    print("8. Exit")
    print("-"*50)

def main_menu():
    """
    Main interactive menu system using match case
    """
    print("\n" + "="*50)
    print("STUDENT ACADEMIC PERFORMANCE SYSTEM")
    print("="*50)
    print(f"Loading student records...")
    print(f"{len(students)} student profiles loaded successfully.")
    print(f"Department: {department_info[0]}, {department_info[1]}, {department_info[2]}")
    
    while True:
        display_menu()
        
        try:
            choice = input("\nEnter your choice (1-8): ").strip()
            
            match choice:
                case "1":  # View all students
                    print("\n" + "-"*50)
                    print("LIST OF STUDENTS:")
                    print("-"*50)
                    for i, name in enumerate(student_names, 1):
                        print(f"{i}. {name}")
                    print("-"*50)
                    
                case "2":  # Add new student
                    add_new_student()
                    # Update student_names list
                    student_names.clear()
                    student_names.extend(students.keys())
                    
                case "3":  # Check eligibility
                    print("\n" + "-"*50)
                    print("GRADUATION ELIGIBILITY CHECK")
                    print("-"*50)
                    name = input("Enter student name: ").strip()
                    eligible, message = check_graduation_eligibility(name)
                    print(message)
                    
                case "4":  # Find top performer
                    print("\n" + "-"*50)
                    print("TOP PERFORMER")
                    print("-"*50)
                    top_name, top_data = find_top_performer()
                    if top_name:
                        print(f"Name: {top_name}")
                        print(f"Matric: {top_data['matric']}")
                        print(f"CGPA: {top_data['cgpa']}")
                        print(f"Courses: {top_data['courses']}")
                    else:
                        print("No students found.")
                    
                case "5":  # Demonstrate slicing and sets
                    demonstrate_slicing()
                    demonstrate_set_operations()
                    
                case "6":  # Test grade conversion
                    print("\n" + "-"*50)
                    print("GRADE CONVERSION TEST")
                    print("-"*50)
                    try:
                        score = float(input("Enter score (0-100): "))
                        if 0 <= score <= 100:
                            grade = score_to_grade(score)
                            feedback = grade_feedback(grade)
                            print(f"Score: {score} -> Grade: {grade}")
                            print(f"Feedback: {feedback}")
                        else:
                            print("Score must be between 0 and 100")
                    except ValueError:
                        print("Please enter a valid number.")
                    
                case "7":  # Validate input
                    print("\n" + "-"*50)
                    print("INPUT VALIDATION TEST")
                    print("-"*50)
                    print("Testing age and CGPA validation...")
                    age, cgpa = validate_input()
                    print(f"Validated - Age: {age}, CGPA: {cgpa}")
                    
                case "8":  # Exit
                    print("\n" + "="*50)
                    print("Exiting the system...")
                    print("Goodbye!")
                    print("="*50)
                    sys.exit(0)
                    
                case _:
                    print("Invalid choice! Please enter a number between 1-8.")
                    
        except KeyboardInterrupt:
            print("\n\nProgram interrupted. Exiting...")
            sys.exit(0)
        except Exception as e:
            print(f"An error occurred: {e}")