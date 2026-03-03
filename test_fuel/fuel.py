def main():
    x, y = convert("Fraction: ")
    z = gauge(x, y)
    if z >= 99:
        print("F")
    elif z <= 1:
        print("E")
    else:
        z = str(z) + "%"
        print(z)
def convert(fraction):
    while True:
        try:
            x, y = input(prompt).split("/")
            if "." not in x and "." not in y:
                x = int(x)
                y = int(y)
                if y == 0:
                    print("Can't divide by zero")
                elif x <= y:
                    return x, y
        except ValueError:
            print("This is not a fraction.")
        else:
            print("Incorrect Value")
def gauge(x, y):
    z = x/y
    z = z * 100
    z = round(z, 0)
    z = int(z)
    return z


if __name__ == "__main__":
    main()


