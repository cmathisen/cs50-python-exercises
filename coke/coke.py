def main():
    amount_due = 50
    acceptable_coins = [5, 10, 25]

    while amount_due > 0:
        print("Amount due:", amount_due)

        inserted = int(input("Insert coin: "))
        if (inserted not in acceptable_coins):
            continue

        amount_due -= inserted

    print("Change owed:", abs(amount_due))

main()
