def main():
    equation = input('Expression: ').strip().lower()
    x, y, z = equation.split(' ')
    x = float(x)
    z = float(z)
    val = None
    match y:
        case '+':
            val = x + z
        case '-':
            val = x - z
        case '*':
            val = x * z
        case '/':
            val = x / z

    print(f"{val:.1f}")

main()
