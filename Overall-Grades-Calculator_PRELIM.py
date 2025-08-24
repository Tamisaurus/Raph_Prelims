def get_valid_int(prompt, min_value = 0):
    while True:
        try:
            value = int(input(prompt))
            if value < min_value:
                print(f"Invalid input. Please enter a value between {min_value} and {value}.")
            else :
                return value
        except ValueError:
            print(f"Invalid input. Please enter a value between {min_value} and {value}.")

def get_valid_float(prompt, min_value = 0, max_value = 100):
    while True:
        try:
            value = float(input(prompt))
            if value < min_value or value > max_value:
                print(f"Invalid input. Please enter a value between {min_value} and {value}.")

            else:
                return value
        except ValueError:
                print("Invalid input. Please enter a real number.")
#MAIN PROGRAM

prelim_absences = get_valid_int("Enter your absences in Prelim: ")
midterm_absences = get_valid_int("Enter your absences in Midterm: ")
finals_absences = get_valid_int("Enter your absences in Finals: ")

total_absences = prelim_absences + midterm_absences + finals_absences

if prelim_absences >= 4 or midterm_absences >= 4 or finals_absences >= 4:
        print("\nOverall Grade : FAILED due to excessive number of absences.")
else:
    prelim_exam = get_valid_float(
        "Enter your Prelim Exam Grade: (0-100):")
    prelim_quizzes = get_valid_float(
        "Enter your Prelim Quizzes Grade: (0-100): ")
    prelim_requirements = get_valid_float(
        "Enter your Prelim Requirements Grade: (0-100): ")
    prelim_recitations = get_valid_float(
        "Enter your Prelim Recitations Grade: (0-100): ")


    midterm_exam = get_valid_float(
        "Enter your Midterm Exam Grade: (0-100): ")
    midterm_quizzes = get_valid_float(
        "Enter your Midterm Quizzes Grade: (0-100): ")
    midterm_requirements = get_valid_float(
        "Enter your Midterm Requirements Grade: (0-100): ")
    midterm_recitations = get_valid_float(
        "Enter your Midterm Recitations Grade: (0-100): ")

    finals_exam = get_valid_float(
        "Enter your Finals Exam Grade: (0-100): ")
    finals_quizzes = get_valid_float(
        "Enter your Finals Quizzes Grade: (0-100): ")
    finals_requirements = get_valid_float(
        "Enter your Finals Requirements Grade: (0-100): ")
    finals_recitations = get_valid_float(
        "Enter your Finals Recitations Grade: (0-100): ")
    #ATTENDANCE (#PRELIM)
    prelim_attendance = max(0, 100 - (prelim_absences * 10))

    prelim_class_standing = (0.40 * prelim_quizzes) + (0.30 * prelim_requirements) + (0.30 * prelim_recitations)

    prelim_grade = (0.60 * prelim_exam) + (0.10 * prelim_attendance) + (0.30 * prelim_class_standing)

    #MIDTERM
    midterm_attendance = max(0, 100 - (midterm_absences * 10))

    midterm_class_standing = (0.40 * midterm_quizzes) + (0.30 * midterm_requirements) + (0.30 * midterm_recitations)

    midterm_grade = (0.60 * midterm_exam) + (0.10 * midterm_attendance) + (0.30 * midterm_class_standing)

    #FINALS
    finals_attendance = max(0, 100 - (finals_absences * 10))

    finals_class_standing = (0.40 * finals_quizzes) + (0.30 * finals_requirements) + (0.30 * finals_recitations)

    finals_grade = (0.60 * finals_exam) + (0.10 * finals_attendance) + (0.30 * finals_class_standing)
    #Prelim
    print(f"\nPrelim Attendance Grade : {prelim_attendance : .2f}")
    print(f"\nPrelim Class Standing : {prelim_class_standing : .2f}")
    print(f"\nPrelim Exam Grade : {prelim_exam : .2f}")
    #midterm
    print(f"\nMidterm Attendance Grade : {midterm_attendance : .2f}")
    print(f"\nMidterm Class Standing : {midterm_class_standing : .2f}")
    print(f"\nMidterm Exam Grade : {midterm_exam : .2f}")
    #finals
    print(f"\nFinals Attendance Grade : {finals_attendance : .2f}")
    print(f"\nFinals Class Standing : {finals_class_standing : .2f}")
    print(f"\nFinals Exam Grade : {finals_exam : .2f}")


def prelim_required_grades(target, prelim):
    return (target - (0.20 * prelim)) / 0.80
prelim_req_pass = prelim_required_grades( 75, prelim_grade)
prelim_req_dl = prelim_required_grades(90, prelim_grade)

def midterm_required_grades(target, midterm):
    return (target - (0.20 * midterm)) / 0.80
midterm_req_pass = midterm_required_grades( 75, midterm_grade)
midterm_req_dl = midterm_required_grades(90, midterm_grade)

def finals_required_grades(target, finals):
    return (target - (0.20 * finals)) / 0.80
finals_req_pass = finals_required_grades( 75, finals_grade)
finals_req_dl = finals_required_grades(90, finals_grade)


overall_grade = (prelim_grade + midterm_grade + finals_grade) / 3

if overall_grade >= 90:
    print(f"CONGRATULATIONS  You are a DEAN'S LISTER with an overall grade of {overall_grade:.2f}.")
elif overall_grade >= 75:
    print(f"GOOD JOB! You PASSED with an overall grade of {overall_grade:.2f}.")
else:
    print(f"Sorry, but you didn't pass, Your overall grade is {overall_grade:.2f}."f"Do your best and try harder next time!")
