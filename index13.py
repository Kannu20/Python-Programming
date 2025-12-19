# KBC

# KBC Game in Python (5 Questions)

questions = [
    {
        "question": "Which planet is known as the 'Red Planet'?",
        "options": ["A. Venus", "B. Mars", "C. Jupiter", "D. Saturn"],
        "answer": "B"
    },
    {
        "question": "Who wrote the play 'Romeo and Juliet'?",
        "options": ["A. Charles Dickens", "B. William Shakespeare", "C. Mark Twain", "D. George Orwell"],
        "answer": "B"
    },
    {
        "question": "The computer’s CPU is also known as the ____?",
        "options": ["A. Brain of the computer", "B. Memory of the computer", "C. Input device", "D. Output device"],
        "answer": "A"
    },
    {
        "question": "Which is the largest ocean in the world?",
        "options": ["A. Atlantic Ocean", "B. Indian Ocean", "C. Pacific Ocean", "D. Arctic Ocean"],
        "answer": "C"
    },
    {
        "question": "What is the currency of Japan?",
        "options": ["A. Dollar", "B. Euro", "C. Yen", "D. Peso"],
        "answer": "C"
    }
]

prize_money = [1000, 2000, 5000, 10000, 20000]  

print("Welcome to KBC (Python Version) 🎮")
print("Answer by typing A, B, C or D\n")

total_won = 0

for i, q in enumerate(questions):
    print(f"Question {i + 1} for ₹{prize_money[i]}:")
    print(q["question"])
    for option in q["options"]:
        print(option)

    user_answer = input("Your answer (A/B/C/D): ").strip().upper()

    # validate input
    while user_answer not in ["A", "B", "C", "D"]:
        print("Invalid input! Please enter A, B, C or D only.")
        user_answer = input("Your answer (A/B/C/D): ").strip().upper()

    if user_answer == q["answer"]:
        print("✅ Correct Answer!")
        total_won = prize_money[i]
        print(f"You have won ₹{total_won}\n")
    else:
        print("❌ Wrong Answer!")
        print(f"Correct answer was: {q['answer']}")
        break

print("\n🏁 Game Over!")
print(f"Total amount won: ₹{total_won}")
print("Thank you for playing KBC in Python!")
