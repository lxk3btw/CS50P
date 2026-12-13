def main():
    user_word = input("Input: ")
    final  =  str(remove_vowels(user_word))
    print(final.replace("None",""))

def remove_vowels(word):
    vowels ="aeiouAEIOU"
    for letters in word:
        if letters not in vowels:
            print(letters, end="")

main()
