questions = ("1 + 1?",
             "What planet we're in? ",
             "Fastest Animal? ",
             "Can fish run?",
             "Can whale run?")

choices = (("A. 3", "B. 2", "C. 10", "D. 6"),
            ("A. Mars", "B. Jupiter", "C. Earth", "D. Venus"),
             ("A. Elephant", "B. Cheetah", "C. Lion", "D. Crocodile"),
              ("A. Yes", "B. No"),
               ("A. Yes", "B. No"))

answers = ("B", "C", "B", "B", "B")
guesses = []

scores = 0
for question in range(5):
    print("---------------------")
    print(questions[question])

    for choice in choices[question]:
        print(choice)

    user_answer = input("Type your answer: ").upper()
    guesses.append(user_answer)

    if user_answer == answers[question]:
        scores += 1
        print("CORRECT!")
    else:
        print("INCORRECT!")
        print(f"{answers[question]} is the correct answer")
    print()


print("---------------------")
print("        RESULT       ")
print("---------------------")

print("Correct Answer: ", end=" ")
for answer in answers:
    print(answer, end=" ")
print()

print("Your Answer   : ", end=" ")
for guess in guesses:
    print(guess, end=" ")
print()

print(f"Your score is : {int((scores / len(questions)) * 100)}%")
