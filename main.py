import random


def load_words():
    categories = {}

    try:
        with open("words.txt", "r") as file:
            for line in file:
                line = line.strip()

                if ":" in line:
                    category, word = line.split(":", 1)

                    category = category.strip()
                    word = word.strip().lower()

                    if category not in categories:
                        categories[category] = []

                    categories[category].append(word)

    except FileNotFoundError:
        print("words.txt file not found!")
        exit()

    return categories


def choose_difficulty():

    print("\n===== Difficulty Levels =====")
    print("1. Easy   (8 Lives)")
    print("2. Medium (6 Lives)")
    print("3. Hard   (4 Lives)")

    while True:

        choice = input("Select Difficulty (1-3): ")

        if choice == "1":
            return 8

        elif choice == "2":
            return 6

        elif choice == "3":
            return 4

        else:
            print("Invalid choice. Try again.")


def get_hint(word):
    return f"Hint: Word starts with '{word[0].upper()}'"


def play_game():

    categories = load_words()

    total_score = 0
    wins = 0
    losses = 0

    print("\n====== HANGMAN GAME ======")

    while True:

        print("\nAvailable Categories:")

        category_list = list(categories.keys())

        for index, category in enumerate(category_list, start=1):
            print(f"{index}. {category}")

        try:
            choice = int(input("\nChoose Category Number: "))
            category_name = category_list[choice - 1]

        except:
            print("Invalid Category!")
            continue

        word = random.choice(categories[category_name])

        lives = choose_difficulty()

        guessed_letters = set()

        display = ["_"] * len(word)

        hint_used = False

        print(f"\nCategory Selected: {category_name}")

        while lives > 0:

            print("\n" + "=" * 40)

            print("Word:", " ".join(display))
            print("Lives:", lives)
            print("Score:", total_score)

            if guessed_letters:
                print("Guessed Letters:", ", ".join(sorted(guessed_letters)))

            print("=" * 40)

            print("\nType 'hint' for a hint")

            guess = input("Enter a Letter: ").lower().strip()

            if guess == "hint":

                if not hint_used:
                    print(get_hint(word))
                    hint_used = True
                    total_score -= 5
                else:
                    print("Hint already used!")

                continue

            if len(guess) != 1:
                print("Enter only ONE letter.")
                continue

            if not guess.isalpha():
                print("Only alphabets allowed.")
                continue

            if guess in guessed_letters:
                print("You already guessed that letter.")
                continue

            guessed_letters.add(guess)

            if guess in word:

                for i in range(len(word)):
                    if word[i] == guess:
                        display[i] = guess

                print("Correct Guess!")

            else:

                lives -= 1
                print("Wrong Guess!")

            if "_" not in display:

                print("\n🎉 Congratulations!")
                print("You guessed the word:", word)

                wins += 1
                total_score += 10

                break

        else:

            print("\n❌ Game Over!")
            print("Correct Word Was:", word)

            losses += 1

        print("\n===== Statistics =====")
        print("Wins:", wins)
        print("Losses:", losses)
        print("Score:", total_score)

        play_again = input("\nPlay Again? (y/n): ").lower()

        if play_again != "y":
            print("\n===== Final Statistics =====")
            print("Wins:", wins)
            print("Losses:", losses)
            print("Final Score:", total_score)
            print("\nThanks for Playing!")
            break


play_game()