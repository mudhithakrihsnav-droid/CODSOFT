import random

def get_computer_choice():
    choices = ["rock", "paper", "scissors"]
    return random.choice(choices)

def determine_winner(user, computer):
    if user == computer:
        return "tie"
    elif (user == "rock" and computer == "scissors") or \
         (user == "scissors" and computer == "paper") or \
         (user == "paper" and computer == "rock"):
        return "win"
    else:
        return "lose"

print("🎮 Welcome to Rock-Paper-Scissors Game!")
print("---------------------------------------")

user_score = 0
computer_score = 0

while True:
    user_choice = input("Enter your choice (rock/paper/scissors): ").lower()

    if user_choice not in ["rock", "paper", "scissors"]:
        print("Invalid choice! Please choose rock, paper, or scissors.\n")
        continue

    computer_choice = get_computer_choice()
    print(f"Computer chose: {computer_choice}")

    result = determine_winner(user_choice, computer_choice)

    if result == "tie":
        print("It's a tie!")
    elif result == "win":
        print("You win! 🎉")
        user_score += 1
    else:
        print("You lose! 😢")
        computer_score += 1

    print(f"Score → You: {user_score} | Computer: {computer_score}")

    play_again = input("Do you want to play again? (yes/no): ").lower()
    print()
    if play_again != "yes":
        print("Thanks for playing! 👋")
        break
