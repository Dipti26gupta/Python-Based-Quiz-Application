def quiz_game():
    questions = [
        {
            "question": "What is the capital of France?",
            "options": ["A. Berlin", "B. Madrid", "C. Paris", "D. Rome"],
            "answer": "C"
        },
        {
            "question": "Which planet is known as the Red Planet?",
            "options": ["A. Earth", "B. Mars", "C. Jupiter", "D. Venus"],
            "answer": "B"
        },
        {
            "question": "Who developed Python programming language?",
            "options": ["A. Guido van Rossum", "B. Elon Musk", "C. Bill Gates", "D. Mark Zuckerberg"],
            "answer": "A"
        }
    ]

    score = 0

    print("Welcome to the Python Quiz Game!\n")
    for i, q in enumerate(questions, start=1):
        print(f"Q{i}: {q['question']}")
        for option in q["options"]:
            print(option)
        
        user_answer = input("Enter your answer (A/B/C/D): ").strip().upper()

        if user_answer == q["answer"]:
            print("✅ Correct!\n")
            score += 1
        else:
            print(f"❌ Wrong! The correct answer was {q['answer']}.\n")

    print("🎯 Quiz Completed!")
    print(f"Your final score is {score}/{len(questions)}")

    if score == len(questions):
        print("🏆 Excellent! You got all answers correct!")
    elif score >= len(questions) // 2:
        print("👍 Good job! But you can improve.")
    else:
        print("📚 Keep practicing and try again!")
