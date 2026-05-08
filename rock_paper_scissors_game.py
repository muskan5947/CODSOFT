import random

print("Rock Paper Scissors Game")

items = ["rock", "paper", "scissors"]

play = "yes"

while play == "yes":

    my_choice = input("Enter rock, paper or scissors: ")
    my_choice = my_choice.lower()

    pc_choice = random.choice(items)

    print("My choice is:", my_choice)
    print("Computer choice is:", pc_choice)

    if my_choice == pc_choice:
        print("Match Draw!")

    elif my_choice == "rock":
        if pc_choice == "scissors":
            print("I Won!")
        else:
            print("Computer Won!")

    elif my_choice == "paper":
        if pc_choice == "rock":
            print("I Won!")
        else:
            print("Computer Won!")

    elif my_choice == "scissors":
        if pc_choice == "paper":
            print("I Won!")
        else:
            print("Computer Won!")

    else:
        print("Wrong input entered!")

    play = input("Want to play again? (yes/no): ").lower()

print("Game Over")