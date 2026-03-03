def main():
    x, y = check_if_fraction("Fraction: ")
    z = convert_fraction(x, y)
    if z >= 99:
        print("F")
    elif z <= 1:
        print("E")
    else:
        z = str(z) + "%"
        print(z)
def check_if_fraction(prompt):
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
def convert_fraction(x, y):
    z = x/y
    z = z * 100
    z = round(z, 0)
    z = int(z)
    return z

main()

