#from validator_collection import validators
import validators

def main():
    print(validate2(input("What's your email address? ").strip()))

def validate(email):
    try:
        validators.email(email)
        return 'Valid'
    except:
        return 'Invalid'

def validate2(email):
    if validators.email(email):
        return 'Valid'
    return 'Invalid'

if __name__ == '__main__':
    main()
