def main():
    value = input("Enter some input: ")
    print(convert(value))

def convert(value = ''):
    newInput = value.replace(':)', '🙂')
    return newInput.replace(':(', '🙁')

main()
