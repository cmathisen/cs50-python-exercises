def main():
    string = input("camelCase: ")
    newString = ''
    for letter in string:
        if letter.isupper():
            newString += '_'
        newString += letter.lower()
    print(newString)

main()
