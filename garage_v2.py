garage = []
vw_group = ["virtus", "polo", "taigun", "tiguan", "jetta", "passat", "arteon", "tourag", "golf"]

x = input("enter a car name:  (type 'exit' to quit) ")
while x != "exit":
    garage.append(x)
    x = input("enter a car name:  (type 'exit' to quit) ")

print(f"Cars in the garage:{garage}")
print(f"Total cars: {len(garage)}")
for car in garage:
    if car in vw_group:
        print("peak taste!")
    break