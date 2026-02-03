from datetime import date
import re
import sys
import inflect

def main():
    birthday = get_date()
    datetime = convert_date(birthday)
    minutes = convert_to_minutes(datetime)
    p = inflect.engine()
    str = p.number_to_words(minutes, andword='').capitalize()
    print(f'{str} minutes')

def get_date():
    birthday = input("Date of Birth: ").strip()
    if _ := re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}', birthday):
        return birthday
    sys.exit('Invalid date')

def convert_date(birthday):
    year, month, day = birthday.split('-')
    return date(int(year), int(month), int(day))

def convert_to_minutes(date):
    days_old = date.today() - date
    return days_old.days * 24 * 60

if __name__ == "__main__":
    main()
