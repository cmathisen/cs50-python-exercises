def main():
    percentage = get_percentage()
    output = get_output(percentage)
    print(f"{output}")

def get_percentage():
        while True:
            fraction = input('Fraction: ')
            try:
                x, y = fraction.split('/')
                x = int(x)
                y = int(y)

                # x greater than y, either x/y less than 0
                if x > y or x < 0 or y < 0:
                     continue

                return (x / y) * 100
            except (ValueError, ZeroDivisionError):
                pass

def get_output(percentage):
    if 0 <= percentage <= 1:
         return 'E'
    elif 99 <= percentage <= 100:
         return 'F'
    else:
         return str(round(percentage)) + '%'

main()
