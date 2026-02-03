import sys

def main():
    if len(sys.argv) != 3:
        sys.exit('Too few or too many arguments!')
    in_file, out_file = get_files()

def get_files():
    in_file = validate_file(sys.argv[1])
    out_file = validate_file(sys.argv[2])
    return in_file, out_file

def validate_file(file):
    _, type = file.split('.')
    if type not in ['jpg', 'jpeg', 'png']:
        sys.exit(f'File {file} does not have a valid type!')
    return file

if __name__ == '__main__':
    main()
