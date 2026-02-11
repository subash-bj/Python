def fun1(txt):
    return txt+txt

def fun2(txt):
    return txt.title()

print(fun2(fun1("hello")))

# since we have used return statement, first function output will
#act has input for second function