dict = {
    "Baja Taco": 4.25,
    "Burrito": 7.50,
    "Bowl": 8.50,
    "Nachos": 11.00,
    "Quesadilla": 8.50,
    "Super Burrito": 8.50,
    "Super Quesadilla": 9.50,
    "Taco": 3.00,
    "Tortilla Salad": 8.00
}

def main():
    total = []
    while True:
        try:
            item = input("Item: ").title()
            if item in dict:
                price = dict.get(item)
                total.append(price)
                new_total = sum(total)
                print(f"Total: ${new_total:.2f}")
            else:
                print("There is no item in menu with that name")
        except EOFError:
            print(f"End of order\n")
            break
main()
