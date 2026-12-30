questions = ("Which is known as the mother of Programming language?: ",
             "Who developed Linux?: ",
             "Who is the current CEO of Nvidia?: ",
             "GPU stands for-: ")
options = (("A. Python","B. C ","C. Java","D. C++"),
           ("A.Linus Trovalds","B. Jesen Huang","C. Modi","D. Rahul Gandhi"),
           ("A. Salman Khan","B. Neha","C. Jensen Huang","D. Sabrina"),
           ("A. Geo Political Union","B. General Public University","C. Gela Pagus Universe","D. Graphic Processing Unit"))
answers = ("B","A","C","D")
guesses = []
score = 0
question_num = 0

for question in questions:
    print("-----------------")
    print(question)
    for option in options[question_num]:
        print(option)
    guess = input("Enter (A,B,C,D): ").upper()
    guesses.append(guess)
    if guess == answers[question_num]:
        score += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question_num]} is the correct answer!")
    question_num += 1
print("-----------------")    