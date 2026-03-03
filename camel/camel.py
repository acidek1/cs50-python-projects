def main():
    case = input("What you want to transform from camelCase: ")
    snake = transform_camel(case)
    print("camelCase: " + case)
    print(f"snake_case: {snake}")

def transform_camel(camel):
    letters = []
    for letter in camel:
        letters.append(letter)
    transformed_letters = []
    for letter in letters:
        if letter.isupper():
            transformed_letters.append("_")
            transformed_letters.append(letter)
        else:
            transformed_letters.append(letter)
    snake = "".join(transformed_letters)
    snake = snake.lower()
    return snake
main()

