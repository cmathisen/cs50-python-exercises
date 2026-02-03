import re
import sys

def main():
    ip = input("IPv4 Address: ").strip()
    output = validate(ip)
    print(output)

def validate(ip):
    parts = ip.split('.')
    if len(parts) != 4:
        return False
    for part in parts:
        try:
            if (len(part) > 1 and part[0] == '0') or not 0 <= int(part) <= 255:
                return False
        except:
            return False

    if match := re.match(r'^([0-9]{1,3}\.){3}[0-9]{1,3}$', ip):
        return True
    return False

if __name__ == "__main__":
    main()
