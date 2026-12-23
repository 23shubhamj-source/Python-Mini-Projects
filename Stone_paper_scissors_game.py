
             #PROJECT - 2

head_= "Stone-Paper-Scissors Game"
print(head_.center(40,"="))
print("\n")

"""
Stone-Paper-Scissors Game
Made by: Shubham Mangesh Jadhav

How it works:
I mapped the choices to numbers to make comparing them easier:
r (rock) = 1, p (paper) = 0, s (scissors) = -1

1. Takes input from the user ('r', 'p', or 's') and converts it to lowercase.
2. Uses random.choice() so the computer picks 1, 0, or -1.
3. Uses a reverse dictionary to turn those numbers back into words and prints both choices.
4. Checks the result using if/else:
   - Same number -> Draw
   - 1 vs -1 (rock beats scissors), 0 vs 1 (paper beats rock), -1 vs 0 (scissors beats paper) -> User wins
   - Anything else -> Computer wins
"""

import random

"""1 is a rock,
 0 is a paper and 
    -1 is a scissors"""

comp=random.choice([1,0,-1])

dic={"r":1,"p":0,"s":-1}
reverse_dict={1:"rock",0:"paper",-1:"scissors"}

user_dict=input("Enter your choice(r=rock,p=paper,s=scissors):").lower()
user=dic[user_dict]

print(f"You have chosen {reverse_dict[user]} and computer has chosen {reverse_dict[comp]}.")

if user==comp:
    print("It's a draw.")

else:
    if (user==1 and comp==-1):
        print("You win!!")
    if (user==0 and comp==1) :
        print("You win!!")
    if (user==-1 and comp==0):
        print("You win!!")
    elif(user==1 and comp==0) or(user==0 and comp==-1)or (user==-1 and comp==1):
        print("Computer wins!!")
        print("Sorry, try next time!!")
    elif (user==0 and comp==-1):
        print("Computer wins!!")
        print("Sorry, try next time!!")
    elif (user==-1 and comp==1):
        print("Computer wins!!")
        print("Sorry, try next time!!")
    else:
        print("Invalid input. Please enter a valid input.")


print("To play again, press ENTER!!!  ")

