secret = 1234 
guess = int(input("enter PIN: "))

while guess != secret:
    print("Wrong try again!")
    guess = int(input("enter PIN: "))
print("Correct! Welcome")