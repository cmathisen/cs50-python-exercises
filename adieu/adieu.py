import inflect

def main():
    names = get_names()
    bid_adieu(names)

def get_names():
    names = []
    while True:
        try:
            names.append(input('Name: ').strip())
        except EOFError:
            print('\n')
            return names

def bid_adieu(names):
    farewell = 'Adieu, adieu, to '
    p = inflect.engine()
    print(farewell + p.join(names))

if __name__ == '__main__':
    main()
