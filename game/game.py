import random
import sys

def main():
    diff = level()
    answer = game(diff)
    while True:
            number = guess()
            if number == answer:
                print("Just right!")
                sys.exit()
            elif number >= answer:
                print("Too Large!")
            elif number <= answer:
                print("Too small!")
            else:
                print("Something went wrong")
def level():
    while True:
        try:
            level = int(input("Level: "))
            if level < 1:
                raise ValueError
            else:
                return level
        except ValueError:
            print("This is not an integer.")


def game(diff):
    game = random.randrange(1, diff)
    return game


def guess():
    while True:
        try:
            number = int(input("Guess: "))
            return number
        except ValueError:
            print("This is not an integer.")


main()

