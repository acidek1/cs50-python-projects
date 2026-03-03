import random
import sys

def main():
    level = get_level()
    generate_integer(level)
    sys.exit(0)
def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if level < 4 and level > 0:
                return level
            else:
                print("Select number from 1 to 3")
        except ValueError:
            print("EEE")
def generate_integer(level):
    score = 0
    if level == 1:
        for _ in range(1, 11):
            x = random.randint(0, 9)
            y = random.randint(0, 9)
            z = x + y
            j = 0
            while j < 3:
                try:
                    result = int(input(f"{x} + {y} = "))
                    if result == z:
                        score = score + 1
                        break
                    else:
                        raise ValueError
                except ValueError:
                    j += 1
                    print("EEE")
            if j == 3:
                print(f"Correct answer is {z}")
    elif level == 2:
        for _ in range(1, 11):
            x = random.randint(10, 99)
            y = random.randint(10, 99)
            z = x + y
            j = 0
            while j < 3:
                try:
                    result = int(input(f"{x} + {y} = "))
                    if result == z:
                        score = score + 1
                        break
                    else:
                        raise ValueError
                except ValueError:
                    j += 1
                    print("EEE")
            if j == 3:
                print(f"Correct answer is {z}")
    elif level == 3:
       for _ in range(1, 11):
            x = random.randint(100, 999)
            y = random.randint(100, 999)
            z = x + y
            j = 0
            while j < 3:
                try:
                    result = int(input(f"{x} + {y} = "))
                    if result == z:
                        score = score + 1
                        break
                    else:
                        raise ValueError
                except ValueError:
                    j += 1
                    print("EEE")
            if j == 3:
                print(f"Correct answer is {z}")
    print(f"Your score is {score}.")


if __name__ == "__main__":
    main()
