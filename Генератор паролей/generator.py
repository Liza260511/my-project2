import random
def generate_password(lowercase,uppercase,number,symbols,spin_lowercase,spin_uppercase,spin_number,spin_symbols):
    password=[]
    if lowercase==True:
        for i in range(spin_lowercase):
            letter=random.choice('abcdefghijklmnopqrstuvwxyz')
            password.append(letter)

    if uppercase==True:
        for i in range(spin_uppercase):
            upper=random.choice('ABCDEFGHIGKLMNOPQRSTUVWXYZ')
            password.append(upper)

    if number==True:
        for i in range(spin_number):
            digit=random.choice('0123456789')
            password.append(digit)
            
    if symbols==True:
        for i in range(spin_symbols):
            symbol=random.choice('!@#$%^&*0')
            password.append(symbol)
    random.shuffle(password)
    password=''.join(password)
    return password
result=generate_password(True,True,True,True,True,True,True,True)
print(result)
