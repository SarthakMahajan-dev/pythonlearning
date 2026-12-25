import time

cash = 0
x =int(input("how much does the upgrade cost?"))

while cash < x:
    print(f"cash: ${cash}/{x}")
    time.sleep(1)
    cash += 2

print(f"upgrade unlocked! total balance ${cash}")