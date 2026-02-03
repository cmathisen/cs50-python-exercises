def main():
    percentage = get_percentage()
    output = gauge(percentage)
    print(f"{output}")

def get_percentage():
    while True:
        fraction = input('Fraction: ')
        try:
            return convert(fraction)
        except (ValueError, ZeroDivisionError):
            continue


def convert(fraction):
    x, y = fraction.split('/')
    x = int(x)
    y = int(y)

    # x greater than y, either x/y less than 0
    if x > y or x < 0 or y < 0:
        raise ValueError()

    return round((x / y) * 100)


def gauge(percentage):
    if 0 <= percentage <= 1:
         return 'E'
    elif 99 <= percentage <= 100:
         return 'F'
    else:
         return str(percentage) + '%'


if __name__ == "__main__":
    main()
