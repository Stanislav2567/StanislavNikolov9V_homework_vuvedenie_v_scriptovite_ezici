grades = []
perfectGrades = 0
grade = int(input("Enter a grade: "))
if grade == 0:
    print("No grades.")
else:
    if grade < 2 or grade > 6:
        print("Invalid grade.")
    else:
        grades.append(grade)
    while 1:
        grade = int(input("Enter a grade: "))
        if grade == 0:
            break
        if grade > 6 or grade < 2:
            print("Invalid grade.")
        else:
            grades.append(grade)
            if grade == 6:
                perfectGrades += 1

    gradesSum = 0
    for grade in grades:
        gradesSum += grade  

    if len(grades) > 0:
        averageGrade = gradesSum / len(grades)
        print(f"Average {averageGrade:.2f}")
        print(f"Perfect grades: {perfectGrades}")
    else:
        print("There are no grades.")