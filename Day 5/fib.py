a=0
b=1
n=10
print(a,b,end= " ")
for i in range(n):
    c = a + b
    print(c, end=" ")
    a=b
    b=c

