
#Python code to check and assign grades based on scores and reject invalid scores. The program prompts the user to input a student's score and then evaluates the score to determine the corresponding grade. It also handles invalid inputs by checking if the score is within the valid range of 0 to 100.
try:
    score = int(input("Input the student score here: "))
    if 90 <= score <= 100:
     print("The student's grade is A, Congratulations! ")
    elif 80 <= score <= 89:
        print(" Congratulations! The student's grade is B")
    elif 70 <= score <= 79:
        print("Congratulations! The student's grade is C")
    if 60 <= score <= 70:
        print("The student's grade is D" + "\n" + "You need to work harder to improve your grade.")
    elif 0 <= score < 60:
        print("The student's grade is F. Try harder next time!")
    else:
        print("Invalid input. Please enter an integer between 0 and 100.")
except ValueError:
    print("Invalid input. Please enter an integer between 0 and 100.")