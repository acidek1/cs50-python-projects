def change():
    due = 50
    print(f"Amount Due: {due}")
    while due > 0:
            coins = int(input("Insert Coin: "))
            if coins == 5 or coins == 10 or coins == 25:
                due -= coins
                if due > 0:
                    print(f"Amount Due: {due}")
                else:
                     change_owed =- due
                     print(f"Change Owed: {change_owed}")
            else:
                print("Amount Due: 50")
change()
