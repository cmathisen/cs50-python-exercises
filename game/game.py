import random

def main():
    level = get_level()
    number = random.randint(1, level)
    play_game(number)

# Get an upper bound from the user
def get_level():
    while True:
        try:
            level = int(input('Level: '))
            if level < 1:
                continue
            return level
        except ValueError:
            continue

# Given a number, let the user guess until correct
def play_game(number):
    while True:
        try:
            guess = int(input('Guess: '))
        except ValueError:
            continue

        if guess < 1:
            continue

        if guess > number:
            print('Too large!')
        elif guess < number:
            print('Too small!')
        else:
            print('Just right!')
            break

if __name__ == '__main__':
    main()
