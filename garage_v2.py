garage = []

x = input("enter a car name:  (type 'exit' to quit) ")
while x != "exit":
    garage.append(x)
    x = input("enter a car name:  (type 'exit' to quit) ")

if "virtus" in garage:
    print("Peak taste")

print(f"Cars in the garage:{garage}")
print(f"Total cars: {len(garage)}")