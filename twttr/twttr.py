def main():
    word = input("Input: ")
    list_of_letters = shorten_words(word)
    print(f"Output: {list_of_letters}")
def shorten_words(word):
    vovels = "AEIOUaeiou"
    list_of_letters = []
    for letter in word:
        if letter not in vovels:
            list_of_letters.append(letter)
    list_of_letters = "".join(list_of_letters)
    return list_of_letters
if __name__ == "__main__":
    main()
