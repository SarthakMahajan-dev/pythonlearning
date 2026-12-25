boss_hp = 100

while boss_hp > 0:
    damage = int(input("How much damage will u deal?"))
    boss_hp -= damage
    print(f"Boom HIT! boss health: {boss_hp} ")
print("Victory! boss died..")