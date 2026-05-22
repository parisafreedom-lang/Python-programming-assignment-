# Student Grade System / GPA Calculator
# This program calculates the GPA of a student based on course scores and credit units.

def get_grade_and_point(score):
    if score >= 70 and score <= 100:
        return "A", 5
    elif score >= 60:
        return "B", 4
    elif score >= 50:
        return "C", 3
    elif score >= 45:
        return "D", 2
    elif score >= 40:
        return "E", 1
    elif score >= 0:
        return "F", 0
    else:
        return "Invalid", 0


courses = []
total_grade_points = 0
total_credit_units = 0

print("=== Student Grade System / GPA Calculator ===")

number_of_courses = int(input("Enter number of courses: "))

for i in range(number_of_courses):
    print("\nCourse", i + 1)

    course_name = input("Enter course name: ")
    score = float(input("Enter course score: "))
    credit_unit = int(input("Enter credit unit: "))

    grade, grade_point = get_grade_and_point(score)

    if grade == "Invalid":
        print("Invalid score entered. Score must be between 0 and 100.")
        continue

    total_grade_points += grade_point * credit_unit
    total_credit_units += credit_unit

    courses.append({
        "course_name": course_name,
        "score": score,
        "credit_unit": credit_unit,
        "grade": grade,
        "grade_point": grade_point
    })

    print("Grade:", grade)

print("\n=== Result Summary ===")

for course in courses:
    print(course["course_name"], "- Score:", course["score"], 
          "Credit Unit:", course["credit_unit"], 
          "Grade:", course["grade"])

if total_credit_units == 0:
    print("GPA cannot be calculated because total credit unit is zero.")
else:
    gpa = total_grade_points / total_credit_units
    print("Total Grade Points:", total_grade_points)
    print("Total Credit Units:", total_credit_units)
    print("Final GPA =", round(gpa, 2))
