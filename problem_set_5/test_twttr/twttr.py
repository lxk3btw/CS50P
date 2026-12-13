def main():
    user_word = input("Input: ")
    final  =  shorten(user_word)
    print(final)


def shorten(word):
    vowels ="aeiouAEIOU"
    return "".join(letter for letter in word if letter not in vowels)


if __name__ == "__main__":
    main()
