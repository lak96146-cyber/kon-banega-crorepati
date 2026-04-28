import random

# Questions
questions = [
    ["Prime Minister of India?", ["A. Modi", "B. Rahul", "C. Kejriwal", "D. Shah"], "A"],
    ["5 + 7 = ?", ["A. 10", "B. 11", "C. 12", "D. 13"], "C"],
    ["Red Planet?", ["A. Earth", "B. Mars", "C. Venus", "D. Jupiter"], "B"],
    ["Capital of India?", ["A. Mumbai", "B. Delhi", "C. Kolkata", "D. Chennai"], "B"],
    ["Fastest animal?", ["A. Lion", "B. Tiger", "C. Cheetah", "D. Leopard"], "C"],
    ["Father of Computer?", ["A. Newton", "B. Babbage", "C. Einstein", "D. Tesla"], "B"],
    ["Largest ocean?", ["A. Indian", "B. Atlantic", "C. Arctic", "D. Pacific"], "D"],
    ["Plants use?", ["A. O2", "B. N2", "C. CO2", "D. H2"], "C"],
    ["Cricket invented in?", ["A. India", "B. Aus", "C. England", "D. SA"], "C"],
    ["HTML stands for?", ["A. Hyper Tool", "B. Hyper Text Markup Language", "C. High Text", "D. None"], "B"],
    ["Python is?", ["A. Snake", "B. Language", "C. Game", "D. OS"], "B"]
]

prize = [1000,2000,5000,10000,20000,40000,80000,160000,320000,640000]

# START MENU FUNCTION
def start_menu():
    while True:
        print("\n🎮 KBC GAME 🎮")
        print("1. Start Game")
        print("2. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1" or choice == "2":
            return choice
        else:
            print("❌ Invalid input! Enter 1 or 2 only.")

# GAME FUNCTION
def play_game():
    score = 0
    used_5050 = False
    used_skip = False

    qs = random.sample(questions, 10)

    for i in range(10):
        q = qs[i]

        print(f"\n💰 Question {i+1} for ₹{prize[i]}")
        print(q[0])

        for opt in q[1]:
            print(opt)

        print("\nLifelines:")
        print("1. 50-50", "(Used)" if used_5050 else "")
        print("2. Skip", "(Used)" if used_skip else "")

        while True:
            ans = input("Answer (A/B/C/D or 1/2): ").strip().upper()

            # 50-50
            if ans == "1":
                if used_5050:
                    print("Already used!")
                else:
                    used_5050 = True
                    correct = q[2]

                    wrong = [o for o in q[1] if o[0] != correct]
                    remove = random.sample(wrong, 2)

                    print("\nRemaining options:")
                    for o in q[1]:
                        if o not in remove:
                            print(o)

                continue

            # Skip
            elif ans == "2":
                if used_skip:
                    print("Already used!")
                else:
                    used_skip = True
                    print("⏭ Question Skipped")
                    break

            # Normal Answer
            elif ans in ["A","B","C","D"]:
                if ans == q[2]:
                    print("✅ Correct!")
                    score = prize[i]
                else:
                    print("❌ Wrong!")
                    print("Correct answer:", q[2])
                    print(f"🏆 You won ₹{score}")
                    return
                break

            else:
                print("Invalid input! Try again.")

    print(f"\n🏆 Congratulations! You won ₹{score}")

# MAIN LOOP
while True:
    choice = start_menu()

    if choice == "1":
        play_game()
    else:
        print("👋 Goodbye!")
        break