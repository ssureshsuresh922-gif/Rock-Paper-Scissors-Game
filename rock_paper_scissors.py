
import random

choices = ["rock", "paper", "scissors"]

rules = {
    "rock": "scissors",
    "paper": "rock",
    "scissors": "paper"
}

shortcuts = {
    "r": "rock",
    "p": "paper",
    "s": "scissors"
}

while True:
    user_score = 0
    computer_score = 0

    print("\nROCK PAPER SCISSORS")
    print("Best of 5 - First to 3 wins!")

    while user_score < 3 and computer_score < 3:

        user = input("\nChoose rock, paper, scissors (r/p/s): ").lower()

        user = shortcuts.get(user, user)

        if user not in choices:
            print("Invalid input! Try again.")
            continue

        computer = random.choice(choices)

        print("You chose:", user)
        print("Computer chose:", computer)

        if user == computer:
            print("It's a Tie!")

        elif rules[user] == computer:
            print("You Win!")
            user_score += 1

        else:
            print("Computer Wins!")
            computer_score += 1

        print("Your Score:", user_score)
        print("Computer Score:", computer_score)

    if user_score == 3:
        print("\nCongratulations! You won!")
    else:
        print("\nComputer won!")

    again = input("\nDo you want a rematch? (yes/no): ").lower()

    if again != "yes":
        print("Thank you for playing!")
        break
