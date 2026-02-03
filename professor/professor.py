import random

def main():
    problems = []
    level = get_level()

    for _ in range(10):
        x = generate_integer(level)
        y = generate_integer(level)
        problems.append([x, y, x + y])

    score = 0
    for problem in problems:
        attempt = 1
        while attempt <= 3:
            user_answer = None
            try:
                user_answer = int(input(f"{problem[0]} + {problem[1]} = "))
            except ValueError:
                pass

            if user_answer != problem[2]:
                print('EEE')
                attempt += 1
            else:
                score += 1
                break

        if attempt == 4:
            print(f"{problem[0]} + {problem[1]} = {problem[2]}")

    print(f"Score: {score}")

def get_level():
    level = None
    while level not in [1, 2, 3]:
        try:
            level = int(input('Level: '))
        except ValueError:
            continue
    return level

def generate_integer(level):
    lower_bound = pow(10, level - 1)
    if lower_bound == 1:
        lower_bound = 0
    upper_bound = pow(10, level) - 1
    return random.randint(lower_bound, upper_bound)

if __name__ == '__main__':
    main()
