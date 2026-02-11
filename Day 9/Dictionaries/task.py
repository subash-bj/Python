programming_dictionary = {"Bug": "An error in a program that prevents the program from running as expected.", "Function": "A piece of code that you can easily call over and over again."}
colour_fruits={
    "Apple": "red",
    "Orange": "orange",
    "Banana": "yellow",
}

print(colour_fruits["Apple"],colour_fruits["Banana"])
colour_fruits["pomo"]= "red"
print(f"Before editing the dic: {colour_fruits}")

#wiping out the dict
programming_dictionary = {}
print(f"I have wipied out the dic: {programming_dictionary}")

#edit the dict

colour_fruits["Apple"]= "light red"
colour_fruits["pomo"]= "dark red"
print(f"After editing the dic {colour_fruits}")

#looping through dic

for key in colour_fruits:
    print(f"Output through loops {key,colour_fruits[key]}")
