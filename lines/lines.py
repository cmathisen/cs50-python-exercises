import sys

def main():
    if len(sys.argv) < 2:
        sys.exit('Too few arguments!')
    elif len(sys.argv) > 2:
        sys.exit('Too many arguments!')
    file = get_file()
    lines = get_lines(file)
    print(lines)

def get_file():
    file = sys.argv[1]
    _, type = file.split('.')
    if type != 'py':
        sys.exit('Must give a .py file!')
    return file

def get_lines(file):
    lines_code = 0
    try:
        with open(f"{file}") as file:
            for line in file:
                stripped = line.strip()
                if stripped == '' or stripped[0] == '#':
                    continue
                lines_code += 1
    except FileNotFoundError:
        sys.exit('File does not exist!')
    return lines_code

if __name__ == '__main__':
    main()
