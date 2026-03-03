

def main():
    greeting = input("Greeting: ").lower().strip()
    money = value(greeting)
    if money == 0:
        print("$0")
    elif money == 20:
        print("$20")
    elif money == 100:
        print("$100")


def value(greeting):
    if "hello" in greeting:
        return 0
    elif greeting.startswith("h"):
        return 20
    else:
        return 100


if __name__ == "__main__":
    main()
