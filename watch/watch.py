import re
import sys

def main():
    print(parse(input("HTML: ")))

def parse(s):
    if match := re.search(r'^.*<iframe.*src="(.*youtube\.com/embed/.*)".*</iframe>', s, re.IGNORECASE):
        _, second = match.group(1).split('/embed/')
        return f'https://youtu.be/{second}'
    return None

if __name__ == "__main__":
    main()
