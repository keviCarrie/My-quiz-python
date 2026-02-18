print("WELCOME TO MY QUIZZ GAME")

Question = input("Do you want to play my quizz game? ")
if Question == "yes":
    print("Okay! Let's play")
else:
    print("Bye")

#score
score = 0
#Question 1
Question = input("Who develop python?")
if Question == "Guido Van Rossum":
    print("Correct ✔️")
    score += 1
else:
    print("Incorrect ❌")

#Question 2
Question = input("What is the correct file extension for the python file? ")
if Question == ".py":
    print("Correct ✔️")
    score += 1
else:
    print("Incorrect ❌")

#Question 3
Question = input("Which function is used to take input from the user? ")
if Question == "input()":
    print("Correct ✔️")
    score += 1
else:
    print("Incorrect ❌")

#Question 4
Question = input("How do you start a comment in python? ")
if Question == "#":
    print("Correct ✔️")
    score += 1
else:
    print("Incorrect ❌")

#Question 5
Question = input("Which keyword starts a function? ")
if Question == "def":
    print("Correct ✔️")
    score += 1
else:
    print("Incorrect ❌")

#Question 6
Question = input("How do you indicate a block of code like if? ")
if Question == "indentation":
    print("Correct ✔️")
    score += 1
else:
    print("Incorrect ❌")

#Question 7
Question = input("Which symbol is used to create a list in python? ")
if Question == "[]":
    print("Correct ✔️")
    score += 1
else:
    print("Incorrect ❌")

#Question 8
Question = input("Which symbol is used to create a dictionary? ")
if Question == "{}":
    print("Correct ✔️")
    score += 1
else:
    print("Incorrect ❌")

#Question 9
Question = input("Which symbol is used to create a tuple? ")
if Question == "()":
    print("Correct ✔️")
    score += 1
else:
    print("Incorrect ❌")

#Question 10
Question = input("What is the name of the tool used to packages? ")
if Question == "pip":
    print("Correct ✔️")
    score += 1
else:
    print("Incorrect ❌")

print("You got " + str(score) + " correct questions answered")
print("you got " + str(round((score/10) * 100,2)) + "%")
print("Thank you for playing🤝")