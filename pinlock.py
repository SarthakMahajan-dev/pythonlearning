import random
secret = random.randint(1000,9999)
guess = int(input("enter PIN: "))

while guess != secret:
    if guess < secret:
        print("Incorrect! PIN is too low")
    else:
        print("Incorrect! PIN is too high")
    guess = int(input("enter PIN: "))
print("Correct! Welcome")