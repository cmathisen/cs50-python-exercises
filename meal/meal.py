def main():
    time = input('What time is it? ').strip()
    convertedTime = convert(time)
    if 7 <= convertedTime <= 8:
        print('breakfast time')
    elif 12 <= convertedTime <= 13:
        print('lunch time')
    elif 18 <= convertedTime <= 19:
        print('dinner time')

def convert(time):
    hours, minutes = time.split(':')
    hours = float(hours)
    minutes = float(minutes)
    return hours + (minutes/60)

if __name__ == "__main__":
    main()
