import string
def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")

def find_first_number(string1):
    for char in string1:
        if char.isdigit():
            return int(char)
    return None

def letter_after_number(s):
    for i in range(len(s) - 1):
        if s[i].isdigit() and s[i + 1].isalpha():
            return True
    return False

def is_valid(s):
    first_number = find_first_number(s)
    number_after_letter = letter_after_number(s)
    letter1 = s[0:2]
    letter2 = s[len(s) - 1]
    x = letter1.isalpha()
    x1 = letter2.isalpha()
    if number_after_letter == True:
        return False
    if first_number == 0:
        return False
    if not x == True:
        return False
    if len(s) < 2 or len(s) > 6:
        return False
    if  x1 == True and first_number != None:
        return False
    if any(char in string.punctuation for char in s):
        return False
    return True
if __name__ == "__main__":
    main()
