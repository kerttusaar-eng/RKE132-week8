from fight import calculate_hit
from read_from_file import read_data
import random

# load data
villains = read_data(r"villains.txt")
heroes = read_data(r"heroes.txt")
weapons = read_data(r"weapons.txt")

# pick random characters + weapons
villain = random.choice(villains)
hero = random.choice(heroes)

hero_weapon = random.choice(weapons)
villain_weapon = random.choice(weapons)


# calculate hits
hero_hit = calculate_hit(hero, hero_weapon)
villain_hit = calculate_hit(villain, villain_weapon)

print(f"{hero} uses {hero_weapon} and hits with power {hero_hit}.")
print(f"{villain} uses {villain_weapon} and hits with power {villain_hit}.")

if hero_hit > villain_hit:
    print(f"{hero} saves the day!")
elif villain_hit > hero_hit:
    print(f"{villain} and the Dark Side wins!")
else:
    print("it's a tie!")