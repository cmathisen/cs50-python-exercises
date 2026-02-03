import re
import sys

def main():
    time = input("Hours: ").strip()
    #print(convert(time))
    print(convert(time))

'''
9:00 AM to 5:00 PM
9 AM to 5 PM
9:00 AM to 5 PM
9 AM to 5:00 PM
Raise a ValueError instead if the input to convert is not in either of those formats or if either time is invalid (e.g., 12:60 AM, 13:00 PM, etc.).
'''
def convert1(s):
    start, end = s.split(' to ')
    validate_format(start)
    validate_format(end)
    start_time, start_suffix = start.split(' ')
    end_time, end_suffix = end.split(' ')
    validate_time(start_time)
    validate_time(end_time)
    new_start = convert_time(start_time, start_suffix)
    new_end = convert_time(end_time, end_suffix)
    return f'{new_start} to {new_end}'

def convert(s):
    match = re.match(r'^(?P<start_h>[1-9]\d?)(?P<start_m>:\d{2})?\s(?P<start_s>(?:A|P)M)\sto\s(?P<end_h>[1-9]\d?)(?P<end_m>:\d{2})?\s(?P<end_s>(?:A|P)M$)', s)
    if not match:
        raise ValueError('Invalid time given')
    start_time = match.group('start_h') + (match.group('start_m') or '')
    end_time = match.group('end_h') + (match.group('end_m') or '')
    validate_time(start_time)
    validate_time(end_time)
    new_start = convert_time(start_time, match.group('start_s'))
    new_end = convert_time(end_time, match.group('end_s'))
    return f'{new_start} to {new_end}'

def convert_time(time, suffix):
    if ':' in time:
        hours, minutes = time.split(':')
    else:
        hours = time
        minutes = None
    if suffix == 'AM':
        if hours == '12':
            hours = '00'
        hours = hours.rjust(2, '0')
    elif suffix == 'PM':
        if not hours == '12':
            hours = str(int(hours) + 12)
    if minutes:
        return f'{hours}:{minutes}'
    return f'{hours}:00'

def validate_format(s):
    if _ := re.search(r'^(\d){1,2}(:\d\d)?\s(A|P)M$', s):
        return
    raise ValueError(f'Invalid format given for {s}')

def validate_time(time):
    if ':' in time:
        hours, minutes = time.split(':')
        if not 0 <= int(minutes) <= 59:
            raise ValueError('Invalid time given')
    else:
        hours = time
    if not 1 <= int(hours) <= 12:
        raise ValueError('Invalid time given')

if __name__ == "__main__":
    main()
