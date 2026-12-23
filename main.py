import json
import random

# ====================== LOAD ALL PLAYERS ======================
try:
    with open("players.json", "r") as file:
        players = json.load(file)
except FileNotFoundError:
    players = {}

# ====================== ASK FOR USERNAME ======================
username = input("Enter your username: ").strip()
while not username:
    username = input("Username cannot be empty. Enter your username: ").strip()

if username in players:
    xp = players[username]["xp"]
    print(f"\nWelcome back, {username}!")
else:
    xp = 0
    players[username] = {"xp": 0}
    print(f"\nWelcome, {username}! New profile created.")

# ====================== SAVE FUNCTION ======================
def save_profile():
    players[username]["xp"] = xp
    with open("players.json", "w") as file:
        json.dump(players, file, indent=4)

# ====================== QUESTIONS BY DIFFICULTY ======================
questions = {
    "Basic Python": {
        "easy": [
            ("Which function prints output?", "1) echo  2) print  3) show", "2"),
            ("Which symbol starts a comment?", "1) #  2) //  3) --", "1"),
            ("What is 2 + 3 * 2?", "1) 10  2) 7  3) 8", "2"),
            ("Which is a string?", "1) 5  2) True  3) 'hi'", "3"),
            ("Which function takes user input?", "1) input  2) scan  3) read", "1"),
        ],
        "medium": [
            ("What is 7 // 2?", "1) 3.5  2) 3  3) 4", "2"),
            ("What is 7 % 2?", "1) 1  2) 3  3) 0", "1"),
            ("What is 2 ** 3?", "1) 6  2) 9  3) 8", "3"),
            ("What is len('code')?", "1) 3  2) 4  3) 5", "2"),
            ("What is the type of 3.0?", "1) float  2) int  3) str", "1"),
        ],
        "hard": [
            ("What is 'ab' * 3?", "1) ab3  2) ababab  3) Error", "2"),
            ("What is 'python'[-1]?", "1) n  2) p  3) o", "1"),
            ("What is bool('False')?", "1) False  2) Error  3) True", "3"),
            ("What is 10 / 5?", "1) 2  2) 2.0  3) 5", "2"),
            ("What is 'hello'[1:3]?", "1) el  2) he  3) ell", "1"),
        ],
    },
    "If-Else": {
        "easy": [
            ("Which keyword starts a condition?", "1) for  2) if  3) def", "2"),
            ("Which checks equality?", "1) ==  2) =  3) !=", "1"),
            ("What goes at the end of an if line?", "1) ;  2) {  3) :", "3"),
            ("Which runs when the if is False?", "1) then  2) else  3) end", "2"),
            ("Which means 'not equal'?", "1) !=  2) ==  3) >=", "1"),
        ],
        "medium": [
            ("Which means 'else if' in Python?", "1) elseif  2) elif  3) elsif", "2"),
            ("What is 5 > 3 and 2 > 4?", "1) False  2) True  3) Error", "1"),
            ("What is 5 > 3 or 2 > 4?", "1) False  2) Error  3) True", "3"),
            ("What is not True?", "1) True  2) False  3) None", "2"),
            ("Which value is treated as False?", "1) 0  2) 1  3) 'a'", "1"),
        ],
        "hard": [
            ("What is 'A' if 3 > 5 else 'B'?", "1) A  2) B  3) Error", "2"),
            ("What is 1 < 2 < 3?", "1) True  2) False  3) Error", "1"),
            ("What is bool([])?", "1) True  2) Error  3) False", "3"),
            ("What is 0 or 7?", "1) True  2) 7  3) 0", "2"),
            ("What is 4 and 9?", "1) 9  2) 4  3) True", "1"),
        ],
    },
}

xp_rewards = {
    "easy": 10,
    "medium": 20,
    "hard": 30
}

# ====================== MAIN GAME LOOP ======================
while True:
    print("\n" + "=" * 45)
    print("             WELCOME TO CODEQUEST")
    print("=" * 45)
    print(f"\nHello, {username}!  |  Current XP: {xp}")
    print("\nWhat would you like to do?")
    print("1. Start Coding Challenge")
    print("2. View My Progress")
    print("3. View Achievements")
    print("4. Exit")
    print("5. View Leaderboard")

    choice = input("\nEnter your choice: ").strip()

    # ---------- 1. CODING CHALLENGE ----------
    if choice == "1":

        # SELECT TOPIC
        print("\nSelect Topic:")
        print("1. Basic Python")
        print("2. If-Else")

        topic_choice = input("\nEnter topic (1/2): ").strip()

        if topic_choice == "1":
            topic = "Basic Python"
        elif topic_choice == "2":
            topic = "If-Else"
        else:
            print("Invalid topic. Returning to menu.")
            continue

        # SELECT DIFFICULTY
        print("\nSelect Difficulty:")
        print("1. easy")
        print("2. medium")
        print("3. hard")

        diff_choice = input("\nEnter difficulty (1/2/3): ").strip()

        if diff_choice == "1":
            level = "easy"
        elif diff_choice == "2":
            level = "medium"
        elif diff_choice == "3":
            level = "hard"
        else:
            print("Invalid difficulty. Returning to menu.")
            continue

        # SELECT QUESTIONS

        selected_questions = random.sample(questions[topic][level], 5)
        reward = xp_rewards[level]

        print(f"\n--- {topic} | {level.upper()} Challenge Started ---")

        correct_count = 0

        for i, question in enumerate(selected_questions, 1):
            print(f"\nQuestion {i}/5")
            print(question[0])
            print(question[1])

            answer = input("Enter your answer: ").strip()

            if answer == question[2]:
                print(f"Correct! +{reward} XP")
                xp += reward
                correct_count += 1
            else:
                print("Wrong answer!")
                print("Correct answer:", question[2])

        print(f"\nYou got {correct_count}/5 correct!")
        print(f"Your total XP: {xp}")
        save_profile()

        # ACHIEVEMENT CHECK
        if xp >= 50:
            print("Achievement unlocked: Python Master!")
        elif xp >= 30:
            print("Achievement unlocked: Python Explorer!")
        elif xp >= 10:
            print("Achievement unlocked: Beginner Coder!")
        else:
            print("Keep practising to unlock your first badge!")

    # ---------- 2. VIEW PROGRESS ----------
    elif choice == "2":
        print("\n==== YOUR PLAYER PROFILE ====")
        print("Username :", username)
        print("Total XP :", xp)

        if xp >= 50:
            print("Level   : Python Master")
        elif xp >= 30:
            print("Level   : Python Explorer")
        elif xp >= 10:
            print("Level   : Beginner Coder")
        else:
            print("Level   : New Player")
        print("=============================")

    # ---------- 3. VIEW ACHIEVEMENTS ----------
    elif choice == "3":
        print("\n==== YOUR ACHIEVEMENTS ====")
        if xp >= 50:
            print("✓ Python Master")
            print("✓ Python Explorer")
            print("✓ Beginner Coder")
        elif xp >= 30:
            print("✓ Python Explorer")
            print("✓ Beginner Coder")
        elif xp >= 10:
            print("✓ Beginner Coder")
        else:
            print("No achievements unlocked yet!")
            print("Complete coding challenges to earn badges.")
        print("===========================")

    # ---------- 4. EXIT ----------
    elif choice == "4":
        save_profile()
        print("\nThanks for playing CodeQuest!")
        print(f"See you next time, {username}!")
        break

    elif choice == "5":
        print("\n======= LEADERBOARD =======")

        sorted_players = sorted(
            players.items(),
            key = lambda item: item[1]["xp"],
            reverse = True
        )

        for rank, (player, data) in enumerate(sorted_players, 1):
            print(f"{rank}. {player} - {data['xp']} XP")

        print("===========================")

    else:
        print("Invalid choice. Please try again.")
