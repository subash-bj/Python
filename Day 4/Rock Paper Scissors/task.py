import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''
game=[rock,paper,scissors]
our_choice=(int(input("what do you choose? Type 0 for Rock, 1 for Paper, 2 for Scissors ")))

if our_choice >=0 and our_choice <=2:
 print(f"our choice is {game[our_choice]}")

cm_choice=random.randint(0,2)


print(f"computer choice is {game[cm_choice]}")

if our_choice >= 3 or our_choice <0:
    print("you have enter invalid number")
elif our_choice==0 and cm_choice==2:
    print("you win")
elif cm_choice==0 and  our_choice==2:
    print("you lose")
elif our_choice < cm_choice:
    print("you lose")
elif cm_choice > our_choice:
    print("you win")
elif cm_choice==our_choice:
    print("its draw")



