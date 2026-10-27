letters : str = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers : str= "0123456789"
symbols: str = "!@#$%^&*()-_=+[]{};:,.?/<>"
characters : str = letters

import secrets
while True:
    minimum_length : int = 1
    while True:
        try:
            digits : int = int(input('How many digits would you like as your password: '))
            if digits <= 0:
                print('Please input a positive number')
            else:
                break
        except ValueError:
            print('Please input a valid number')

    while True:
        num : str = input('Would you like numbers to be in the password? (y/n) ')
        if num != 'y' and num != 'n':
            print('Please input y or n')
        else:
            break

    while True:
        sym : str = input('Would you like symbols to be in the password? (y/n) ')
        if sym != 'y' and sym != 'n':
            print('Please input y or n')
        else:
            break
    new_digit : int = digits
    
    if num == 'y':
        new_digit = new_digit - 1
        minimum_length = minimum_length + 1

    if sym == 'y':
        new_digit = new_digit - 1
        minimum_length = minimum_length + 1

    if minimum_length > digits:
        print(f'Password must be at least {minimum_length} characters long.')
    else:
        break
        
password : list = []

letter = secrets.choice(letters)
password.append(letter)
new_digit = new_digit - 1

if num == 'y':
    number = secrets.choice(numbers)
    password.append(number)
    characters += numbers
    
if sym == 'y':
    symbol = secrets.choice(symbols)
    password.append(symbol)
    characters += symbols

for i in range(new_digit):
    password.append(secrets.choice(characters))

secrets.SystemRandom().shuffle(password)
password = ''.join(password)
print(password)
