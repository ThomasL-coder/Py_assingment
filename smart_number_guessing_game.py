import random


def choose_difficulty():
    while True:
        choice = input("Choose difficulty Easy (Guess from 1 to 10, 5 attempts) or Hard (Guess from 1 to 50 , 3 attempts): ").strip().lower()

        if choice in ("e", "easy"):
            return 10, 5
        if choice in ("h", "hard"):
            return 50, 3

        print("Please select 'Easy' or 'Hard'.")


def get_int_input(prompt):
    while True:
        user_input = input(prompt)
        try:
            return int(user_input)
        except ValueError:
            print("ERROR: Invalid input. Please enter a whole number.")


def play_round():
    max_number, attempts_left = choose_difficulty()
    secret = random.randint(1, max_number)

    print(f"\nI'm thinking of a number between 1 and {max_number}.")
    print(f"You have {attempts_left} attempts.\n")

    attempts_used = 0

    while attempts_left > 0:
        guess = get_int_input(
            f"Enter your guess (Attempts left: {attempts_left}): "
        )

        if guess < 1 or guess > max_number:
            print(f"Please guess a number between 1 and {max_number}.\n")
            continue

        attempts_used += 1
        attempts_left -= 1

        if guess < secret:
            print("Guess Too Low!\n")
        elif guess > secret:
            print("Guess Too High!\n")
        else:
            print(f"Correct! You guessed it in {attempts_used} attempts.\n")
            return

    print(f"Game Over! You ran out of attempts. The number was {secret}.\n")


def main():
    print("< Smart Number Guessing Game >\n")

    while True:
        play_round()
        again = input("Play again? (Y/N): ").strip().lower()    # Removes extra spaces and converts to lowercase
        if again not in ("y", "yes"):   # Accepte Y, y, YES, yes,  Yes  
            print("\nThanks for playing!")
            break


if __name__ == "__main__":
    main()