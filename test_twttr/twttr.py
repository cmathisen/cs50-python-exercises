def main():
    word = input('Input: ').strip()
    print('Output:', shorten(word))


def shorten(word):
    new_string = ''
    vowels = ['a', 'e', 'i', 'o', 'u']
    for letter in word:
        if letter.lower() in vowels:
            continue
        new_string += letter

    return new_string


if __name__ == "__main__":
    main()
