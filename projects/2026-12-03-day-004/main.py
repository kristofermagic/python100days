import random

"""Daily Python course project."""
#Day 4 Rock Paper Scissors


def practice():
    #list printing a random friend from a list
    friends = ["Kevin", "Karen", "Jim", "Oscar", "Toby"]
    print(friends)

    #option 1
    print(random.choice(friends))

    #option 2
    num = random.randint(0, len(friends)-1)
    print(friends[num])


def printChoice(choice):
    if choice == 0: # Rock
        print('''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
''')
    elif choice == 1: # Paper
        print('''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
    ''')
    elif choice == 2: # Scissors
        print('''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
''')
def playgame():
    
    print("Welcome to Rock Paper Scissors!")
    user_choice = input("What do you choose? Type 0 for Rock, 1 for Paper or 2 for Scissors.\n")
    user_choice = int(user_choice)
    if user_choice >= 3 or user_choice < 0:
        print("You typed an invalid number, you lose!")
    else:
        choices = ["Rock", "Paper", "Scissors"]
        print(f"You chose: {choices[user_choice]}")
        printChoice(user_choice)
        computer_choice = random.randint(0, 2)
        print(f"Computer chose: {choices[computer_choice]}")
        printChoice(computer_choice)

        if user_choice == computer_choice:
            print("It's a draw!")
        elif (user_choice == 0 and computer_choice == 2) or (user_choice == 1 and computer_choice == 0) or (user_choice == 2 and computer_choice == 1):
            print("You win!")
        else:
            print("You lose!")      
   
def main():
    print("Ready for today's Python project!")
    playgame()
    #practice()



if __name__ == "__main__":
    main()
