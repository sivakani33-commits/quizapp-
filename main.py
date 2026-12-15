from quiz import start_quiz


def main():
    while True:
        print("\n===== QUIZ APP MENU =====")
        print("1. Start Quiz")
        print("2. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            start_quiz()

            replay = input(
                "\nDo you want to replay? (yes/no): "
            ).lower().strip()

            if replay != "yes":
                print("Thank you for playing!")
                break

        elif choice == "2":
            print("Thank you for using Quiz App!")
            break

        else:
            print("Invalid choice! Try again.")


if __name__ == "__main__":
    main()