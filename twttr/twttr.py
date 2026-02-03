def main():
    string = input("Input: ")
    new_string = ''
    vowels = ['a', 'e', 'i', 'o', 'u']
    for letter in string:
        if letter.lower() in vowels:
            continue
        new_string += letter

    print(new_string)

main()
