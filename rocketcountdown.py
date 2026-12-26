import time
count = int(input("from what number to count from?"))

if count == 0:
    print("NO 0!(run the program again)")
elif count < 0:
    print("NO NEGATIVE NUMBERS!(run the program again)")
else:
    while count > 0:
        print(count)
        time.sleep(1)
        count -= 1
    print("LIFTOFF!! woops the rocket crashed welp")