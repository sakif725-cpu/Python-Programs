questions = ("Q. Select A","Q. Select B","Q. Select C","Q. Select D")
options = (("1. A","2. B","3. C","4. D"),
           ("1. A","2. B","3. C","4. D"),
           ("1. A","2. B","3. C","4. D"),
           ("1. A","2. B","3. C","4. D"))
answers = ["A","B","C","D"]
guesses = []
question_num = 0
score = 0
for question in questions:
    print("---------------------")
    print(question)
    for option in options[question_num]:
        print(option)
    print("---------------------")
    guess = input("Follow the instructions > ").upper()
    if guess == answers[question_num]:
        print("Instruction followed✅")
        score += 1
    else:
        print("your are not following instructions❌")
    question_num += 1
    efficiency = int((score/4)*100)
    print(f"Your efficiency rate is {efficiency}%")