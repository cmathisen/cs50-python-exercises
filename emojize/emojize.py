import emoji

def main():
    content = input("Input: ")
    print("Output: " + emoji.emojize(content, language='alias'))


if __name__ == "__main__":
    main()
