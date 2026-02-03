def main():
    plate = input("Plate: ")
    if is_valid(plate):
        print("Valid")
    else:
        print("Invalid")


def is_valid(s):
    # Check for length of plate. Must be min 2 and max 6
    if len(s) < 2 or len(s) > 6:
        return False

    # If the first or second characters are not alpha, return false
    if s[0].isalpha() == False or s[1].isalpha() == False:
        return False

    # At this point we know the length of plate is fine and first two chars are alpha
    # We can now loop through the rest of the plate
    number_seen = False
    for i in range(2, len(s)):
        char = s[i]

        # If char is not alnum, not allowed
        if not char.isalnum():
            return False

        # If we've seen a number already and this char is alpha, not allowed
        if char.isalpha() and number_seen:
            return False

        if char.isnumeric():
            # If we haven't seen a number yet and the first is 0, not allowed
            if not number_seen and char == '0':
                return False
            else:
                number_seen = True

    return True


if __name__ == "__main__":
    main()
