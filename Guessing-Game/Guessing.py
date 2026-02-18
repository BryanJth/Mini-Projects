import random

def Inputs(x):
    while True:
        try: 
            x = int(x)
            break
        except ValueError:
            print("Please input a number")
            x = input()
    return x

A = Inputs(input("Please enter a lower bound: "))

B = Inputs(input("Please enter an upper bound: "))
while B <= A:
    B = Inputs(input("Please enter a number higher than the lower bound: "))


Try = Inputs(input("How many tries would you like? "))
while Try <= 0:
    Try = Inputs(input("Please enter a positive number: "))

Target = random.randint(A, B)

i = 0
while i < Try:
    Guess = Inputs(input("Please input a guess: "))
    if Guess < A or Guess > B:
        print("Try Again, provide a number within the bound")
    elif Guess < Target:
        print("Try Again! You guessed too small.")
        i = i + 1
    elif Guess > Target:
        print("Try Again! You guessed too high.")
        i = i + 1
    else:
        print("Congratulations! You got it Correctly!")
        break

if  i == Try:
    print("It was", Target, ", Better Luck Next Time!")
