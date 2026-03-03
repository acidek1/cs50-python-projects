
def nameAsking():
    names = []
    while True:
        try:
            name = input("Name: ").strip().capitalize()
            names.append(name)
        except EOFError:
            print("\n")
            if len(names) == 1:
                print(f"Adieu, adieu, to {', '.join(names)}")
            elif len(names) == 2:
                print(f"Adieu, adieu, to {names[0]} and {names[1]}")
            elif len(names) >= 2:
                print(f"Adieu, adieu, to {", ".join(names[:-1])}, and {names[-1]}")
            break
nameAsking()
