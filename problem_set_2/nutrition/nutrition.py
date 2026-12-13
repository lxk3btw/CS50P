fruits = {
    "Apple": 130,
    "Avocado": 50,
    "Banana": 110,
    "Cantaloupe": 50,
    "Grapefruit": 50,
    "Grapes": 90,
    "HoneydewMelon": 50,
    "Kiwifruit": 90,
    "Lemon": 90,
    "Lime": 20,
    "Nectarine": 60,
    "Orange": 80,
    "Peach": 60,
    "Pear": 100,
    "Pineapple": 50,
    "Plums": 70,
    "Strawberries": 50,
    "Sweet Cherries": 100,
    "Tangerine": 50,
    "Watermelon": 80
}

def main():
    user_fruit = input("Item: ")
    calories(user_fruit)



def calories(a):
    a = a.title().strip()
    if a in fruits:
        print(fruits[a])


main()
