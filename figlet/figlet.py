import random
import sys
from pyfiglet import Figlet

def main():
    figlet = Figlet()
    valid_fonts = figlet.getFonts()
    if len(sys.argv) == 1:
        # no args given, use random font
        chosen_font = random.choice(valid_fonts)
    elif len(sys.argv) == 3:
        # 3 args given, now check if second is -f/--font
        if sys.argv[1] not in ['-f', '--font']:
            sys.exit('Neither -f/--font specified!')
        chosen_font = sys.argv[2]
        if chosen_font not in valid_fonts:
            sys.exit(f"Invalid font '{chosen_font}' given!")
    else:
        sys.exit('Too many or too few arguments!')

    figlet.setFont(font=chosen_font)
    content = input('Input: ')
    print('Output:\n' + figlet.renderText(content))

if __name__ == "__main__":
    main()
