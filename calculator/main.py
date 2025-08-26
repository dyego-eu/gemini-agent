import sys

from pkg.calculator import Calculator
from pkg.render import render
from render_html import render_html


def main():
    calculator = Calculator()
    html_file = None

    if '--html' in sys.argv:
        try:
            html_index = sys.argv.index('--html')
            html_file = sys.argv[html_index + 1] if html_index + 1 < len(sys.argv) else 'result.html'
        except ValueError:
            html_file = 'result.html'

        sys.argv = [arg for arg in sys.argv if arg != '--html' and arg != html_file]

    if len(sys.argv) <= 1:
        print("Calculator App")
        print('Usage: python main.py "<expression>" [--html <filename.html>]')
        print('Example: python main.py "3 + 5" --html result.html')
        return

    expression = " ".join(sys.argv[1:])

    try:
        result = calculator.evaluate(expression)
        if html_file:
            output_message = render_html(expression, result, html_file)
            print(output_message)
        else:
            to_print = render(expression, result)
            print(to_print)
    except Exception as e:
        print(f"Error: {e}")


if __name__ == "__main__":
    main()
