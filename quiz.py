questions = [
    {
        "question": "1. What is Python?",
        "options": [
            "A. Programming Language",
            "B. Operating System",
            "C. Browser",
            "D. Database"
        ],
        "answer": "A"
    },
    {
        "question": "2. Which keyword defines a function?",
        "options": [
            "A. function",
            "B. def",
            "C. fun",
            "D. define"
        ],
        "answer": "B"
    },
    {
        "question": "3. Which data type stores multiple items?",
        "options": [
            "A. Integer",
            "B. Float",
            "C. List",
            "D. Boolean"
        ],
        "answer": "C"
    },
    {
        "question": "4. Which symbol is used for comments?",
        "options": [
            "A. //",
            "B. <!-- -->",
            "C. **",
            "D. #"
        ],
        "answer": "D"
    },
    {
        "question": "5. Which loop iterates over a sequence?",
        "options": [
            "A. for",
            "B. if",
            "C. def",
            "D. try"
        ],
        "answer": "A"
    }
]


def start_quiz():
    score = 0
    correct = 0
    incorrect = 0

    print("\n===== PYTHON QUIZ =====")

    for q in questions:
        print("\n", q["question"])

        for option in q["options"]:
            print(option)

        while True:
            answer = input("Enter your answer (A/B/C/D): ").upper().strip()

            if answer in ["A", "B", "C", "D"]:
                break
            print("Invalid input! Try again.")

        if answer == q["answer"]:
            print("Correct answer!")
            score += 1
            correct += 1
        else:
            print("Wrong answer!")
            print("Correct answer:", q["answer"])
            incorrect += 1

    print("\n===== FINAL RESULT =====")
    print("Total questions:", len(questions))
    print("Correct answers:", correct)
    print("Incorrect answers:", incorrect)
    print("Final score:", score)

    percentage = (score / len(questions)) * 100
    print("Percentage:", percentage, "%")