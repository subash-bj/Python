print("Welcome to the rollercoaster!")
height = int(input("What is your height in cm? "))


if height >= 120:
    print("You can ride the rollercoaster!")
    age = int(input("What is your age? "))
    if age >=18:
        print("you can ride the rollercoaster by paying 12$")
    else:
        print("you can ride the rollercoaster by paying 7$")
else:
    print("Sorry you have to grow taller before you can ride.")
