import random

def play_game():
    print("\n===== Number Guessing Game =====")
    print("Choose Difficulty Level:")
    print("1. Easy (1-50, 10 attempts)")
    print("2. Medium (1-100, 7 attempts)")
    print("3. Hard (1-200, 5 attempts)")

    choice = input("Enter your choice (1/2/3): ")

    if choice == "1":
        max_num = 50
        attempts = 10
    elif choice == "2":
        max_num = 100
        attempts = 7
    elif choice == "3":
        max_num = 200
        attempts = 5
    else:
        print("Invalid choice! Starting Easy mode.")
        max_num = 50
        attempts = 10

    secret_number = random.randint(1, max_num)

    print(f"\nI have selected a number between 1 and {max_num}.")
    print(f"You have {attempts} attempts to guess it.")

    while attempts > 0:
        try:
            guess = int(input("\nEnter your guess: "))

            if guess < 1 or guess > max_num:
                print(f"Please enter a number between 1 and {max_num}.")
                continue

            if guess == secret_number:
                print("🎉 Congratulations! You guessed the correct number.")
                break
            elif guess < secret_number:
                print("📉 Too Low!")
            else:
                print("📈 Too High!")

            attempts -= 1

            if attempts > 0:
                print(f"Attempts left: {attempts}")
            else:
                print("\n❌ Game Over!")
                print(f"The correct number was: {secret_number}")

        except ValueError:
            print("Please enter a valid integer.")

while True:
    play_game()

    again = input("\nDo you want to play again? (yes/no): ").lower()
    if again != "yes":
        print("\nThanks for playing! 😊")
        break