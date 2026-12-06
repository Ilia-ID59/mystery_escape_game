def show_intro():
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")


def show_menu():
    print("\nWhat do you want to do?")
    print("1. Check the door")
    print("2. Look under the table")
    print("3. Look at the window")


def play_room():
    """Run one round of the game. Returns True if the player escaped."""
    has_key = False

    while True:
        show_menu()
        choice = input("Choose 1, 2, or 3: ").strip()
        print()

        if choice == "1":
            if has_key:
                print("You use the key.")
                print("The door opens!")
                print("Congratulations for Your good escaped!")

                return True
            print("The door is locked.")

        elif choice == "2":
            if has_key:
                print("There is nothing else under the table.")
            else:
                print("You found a small key!")
                has_key = True

        elif choice == "3":
            print("The window is too high to reach.")

        else:
            print("Invalid choice. Please type 1, 2, or 3.")


def ask_play_again():
    answer = input("\nPlay again? (y/n): ").strip().lower()
    return answer == "y"


def main():
    try:
        show_intro()
        while True:
            play_room()
            if not ask_play_again():
                print("Thanks you for playing!")
                break
    except (KeyboardInterrupt, EOFError):
        print("\n\nGame exited. Goodbye!")


if __name__ == "__main__":
    main()