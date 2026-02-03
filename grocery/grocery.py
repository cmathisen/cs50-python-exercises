def main():
    items = {}
    while True:
        try:
            item = get_item()
            if item in items:
                items[item] += 1
            else:
                items[item] = 1
        except EOFError:
            break

    items = dict(sorted(items.items()))
    print_items(items)

def get_item():
    return input().strip().upper()

def print_items(items):
    for item in items:
        print(f"{items[item]} {item}")

main()
