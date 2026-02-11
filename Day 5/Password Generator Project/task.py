import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))
#
# #easy level
#
# for i in range(nr_letters):
#      ran_letter = random.choice(letters)
#      print(ran_letter,end="")
#
# for i in range(nr_symbols):
#      ran_symbol = random.choice(symbols)
#      print(ran_symbol,end="")
#
# for i in range(nr_numbers):
#     ran_number = random.choice(numbers)
#     print(ran_number,end="")

random_pass=[]
for r in range(nr_letters):
    random_letter = random.choice(letters)
    random_pass.append(random_letter)

for r in range(nr_symbols):
    random_symbol = random.choice(symbols)
    random_pass.append(random_symbol)

for r in range(nr_numbers):
    random_number = random.choice(numbers)
    random_pass.append(random_number)

print(random_pass)
random.shuffle(random_pass)
print(random_pass)

# for i in random_pass:
#     print(i,end="")
hard_pass=""
for i in random_pass:
    hard_pass+= i
print(f"Hardest password is {hard_pass}")


