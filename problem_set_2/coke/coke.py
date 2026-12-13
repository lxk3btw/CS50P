print("Amount Due: 50")
money = 0
amountdue = 50
while True:
    coin = int(input("Insert Coin: "))
    if coin == 25 or coin == 10 or coin == 5:
        idk = amountdue - coin
        money = money + coin
        amountdue = amountdue - coin
        if money < 50:
            print(f"Amount Due: {idk}")
            continue
        else:
            break
    else:
        print(f"Amount Due: {amountdue}")

print(f"Change Owed: {money - 50}")
