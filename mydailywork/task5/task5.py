questions = [
    {
        "question": "What is the capital of India?",
        "options": ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"],
        "answer": "B"
    },
    {
        "question": "Which language is used for web apps?",
        "options": ["A. Python", "B. Java", "C. JavaScript", "D. C++"],
        "answer": "C"
    },
    {
        "question": "Who developed Python?",
        "options": ["A. Dennis Ritchie", "B. James Gosling", "C. Guido van Rossum", "D. Elon Musk"],
        "answer": "C"
    },
    {
        "question": "What does CPU stand for?",
        "options": ["A. Central Process Unit", "B. Central Processing Unit", "C. Computer Personal Unit", "D. Central Print Unit"],
        "answer": "B"
    }
]

def run_quiz():
    score = 0
    print("\nWelcome to the Quiz Game!")
    print("Rules: Type the correct option letter (A/B/C/D)\n")

    for q in questions:
        print(q["question"])
        for option in q["options"]:
            print(option)

        user_answer = input("Your answer: ").upper()

        if user_answer == q["answer"]:
            print("Correct!\n")
            score += 1
        else:
            print(f"Wrong! Correct answer is {q['answer']}\n")

    print(f"Final Score: {score}/{len(questions)}")

    if score == len(questions):
        print("Excellent performance!")
    elif score >= len(questions)//2:
        print("Good job!")
    else:
        print("Keep practicing!")

while True:
    run_quiz()
    again = input("\nDo you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("Thank you for playing!")
        break