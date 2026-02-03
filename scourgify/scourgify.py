import sys
import csv

def main():
    in_file, out_file = get_files()
    transform(in_file, out_file)

def get_files():
    if len(sys.argv) != 3:
        sys.exit('Too few or too many args!')
    in_file = validate_file(sys.argv[1].strip())
    out_file = validate_file(sys.argv[2].strip())
    return in_file, out_file

def validate_file(file):
    _, type = file.split('.')
    if type != 'csv':
        sys.exit(f'File {file} is not of type csv!')
    return file

def transform(in_file, out_file):
    try:
        with open(f'{in_file}') as in_file, open(f'{out_file}', 'w') as out_file:
            in_reader = csv.DictReader(in_file)
            out_writer = csv.DictWriter(out_file, fieldnames=['first', 'last', 'house'])
            out_writer.writeheader()
            for student in in_reader:
                last, first = student['name'].split(', ')
                out_writer.writerow({'first': first, 'last': last, 'house': student['house']})
    except FileNotFoundError:
        sys.exit(f'File {in_file} not found!')

if __name__ == '__main__':
    main()
