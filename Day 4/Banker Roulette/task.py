#The choice() method returns a randomly selected element from the specified sequence.

#The sequence can be a string, a range, a list, a tuple or any other kind of sequence.

import random
friends = ["Alice", "Bob", "Charlie", "David", "Emanuel"]
# n=random.choices(friends,weights=[10,2,1,3,4], k=5)
# Unlike random.choice(), which selects a single item, random.choices() allows us to select multiple items making it particularly useful
# for tasks like sampling from a population or generating random data.

#fisrt option
pay=random.choice(friends)
print(f"{pay} will pay the bill")

#second option
l=len(friends)
print(f"length of the list is {l}")

ran_index=random.randint(0,4)
print(f"{friends[ran_index]} will pay the bill")