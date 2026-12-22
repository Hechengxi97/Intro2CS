def greet(name):
    num=len(name)
    print("*"*4+num*"*")
    print("* "+name+" *")
    print("*"*4+num*"*")

greet("Von")

def square(num):
    num_squared = num ** 2
    num_squared=num_squared//100
    new_num=num_squared%10000
    return new_num
    
print(square(1234))
