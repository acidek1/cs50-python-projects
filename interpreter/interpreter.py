def main():
    value = input("Expression:")
    x, y, z = value.split(" ")
    x = int(x)
    z = int(z)
    expression = f"{x} {y} {z}"
    result = eval(expression)
    result = float(result)
    result = round(result, 1)
    print(result)
main()
