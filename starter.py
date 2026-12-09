START_SCORE = 100
MOVE_PENALTY = 5
KEY_BONUS = 20


def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print(f"You start with {START_SCORE} points. Every move costs {MOVE_PENALTY} points.")


def show_menu():
    print("\nWhat do you want to do?")
    print("1. Check the door")
    print("2. Look under the table")
    print("3. Look at the window")


def get_rank(score):
    """Return a rank title based on the final score."""
    if score >= 100:
        return "Master Escaper"
    if score >= 80:
        return "Smart Escaper"
    if score >= 50:
        return "Good Escaper"
    return "Lucky Escaper"


def show_final_score(score, moves):
    print("\n--------- RESULT ---------")
    print(f"Moves used : {moves}")
    print(f"Final score: {score}")
    print(f"Rank       : {get_rank(score)}")
    print("--------------------------")


def play_room():
    """Run one round of the game. Returns (score, moves) when the player escapes."""
    has_key = False
    score = START_SCORE
    moves = 0

    while True:
        show_menu()
        choice = input("Choose 1, 2, or 3: ").strip()
        print()

        if choice not in ("1", "2", "3"):
            print("Invalid choice. Please type 1, 2, or 3.")
            continue

        moves += 1
        score = max(0, score - MOVE_PENALTY)

        if choice == "1":
            if has_key:
                print("You use the key.")
                print("The door opens!")
                print(" Congratulations for Your good escaped!")
                return score, moves
            print("The door is locked.")

        elif choice == "2":
            if has_key:
                print("There is nothing else under the table.")
            else:
                print("You found a small key! (+20 points)")
                has_key = True
                score += KEY_BONUS

        elif choice == "3":
            print("The window is too high to reach.")

        print(f"Score: {score}")


def ask_play_again():
    answer = input("\nPlay again? (y/n): ").strip().lower()
    return answer == "y"


def main():
    try:
        show_intro()
        while True:
            score, moves = play_room()
            show_final_score(score, moves)
            if not ask_play_again():
                print("Thank you for playing!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\n\nGame exited. Goodbye!")


if __name__ == "__main__":
    main()