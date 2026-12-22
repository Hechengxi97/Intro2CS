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

alphabet="abcdefghijklmnopqrstuvwxyz"
def function_1(letter,shift):
    if letter in alphabet:
        index=alphabet.index(letter)
        new_index=(index+shift)%26
        return alphabet[new_index]
    else:
        return letter


def function_2(text,shift):
    new_text=""
    for letter in text:
        if letter in alphabet:
            new_letter=function_1(letter,shift)
            new_text+=new_letter
        else:
            new_text+=letter
    return new_text

def function_3(text):
    num=0
    for letter in text:
        if letter =="e":
            num+=1
    print(num)
    return num



message="bj rjjy mjwj jajwd bjjp"
best_shift = 0
best_count = 0
best_msg = ""

for s in range(1, 26):
    decoded = function_2(message, s)
    e_count = function_3(decoded)
    if e_count > best_count:
        best_count = e_count
        best_shift = s
        best_msg = decoded

print("best shift:", best_shift)
print("message:", best_msg)
    
