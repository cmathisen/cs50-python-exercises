import sys
import csv
from tabulate import tabulate

def main():
    if len(sys.argv) != 2:
        sys.exit('Too few or too many arguments!')
    file = get_file()
    menu = parse_menu(file)
    table = create_table(menu)
    print(table)

def get_file():
    file = sys.argv[1]
    _, type = file.split('.')
    if type != 'csv':
        sys.exit('Did not give .csv file!')
    return file

def parse_menu(file):
    menu = []
    try:
        with open(f"{file}") as file:
            reader = csv.DictReader(file)
            for row in reader:
                menu.append(row)
    except FileNotFoundError:
        sys.exit('File not found!')
    return menu

def create_table(menu):
    return tabulate(menu, headers='keys', tablefmt='grid')

if __name__ == '__main__':
    main()
