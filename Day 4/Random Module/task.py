#module = split a code in to a induvidual module. each module has seperate funcationalities
import random
import my_module

n=random.randint(20,90)
x=random.random()#0.0 <= X <1.0
random_range=random.uniform(10,20)
print(random_range)
print(x)
print(n)
print(my_module.favorite_language)


flip=random.randint(0,1)
if flip==1:
    print("Heads")
else:
    print("Tails")