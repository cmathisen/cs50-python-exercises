def main():
    total = 0
    while True:
        try:
            item = get_item()
            price = get_item_price(item)
            if price > 0:
                total += price
                print(f"Total: ${total:.02f}")
        except EOFError:
            print('\n')
            break

def get_item():
    return input('Item: ').strip().title()

def get_item_price(item):
    menu = get_menu()
    if item in menu:
        return menu[item]
    return 0

def get_menu():
    return {
        "Baja Taco": 4.25,
        "Burrito": 7.50,
        "Bowl": 8.50,
        "Nachos": 11.00,
        "Quesadilla": 8.50,
        "Super Burrito": 8.50,
        "Super Quesadilla": 9.50,
        "Taco": 3.00,
        "Tortilla Salad": 8.00
    }

main()
