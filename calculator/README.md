# Calculator Application

This application is a simple calculator that evaluates mathematical expressions provided as command-line arguments.

## Usage

To use the calculator, run `main.py` with the expression as a command-line argument:

```bash
python main.py "<expression>"
```

For example:

```bash
python main.py "3 + 5"
python main.py "10 - 4"
python main.py "3 * 4 + 5"
python main.py "2 * 3 - 8 / 2 + 5"
```

The application supports addition, subtraction, multiplication, and division.

## Structure

*   `main.py`: The main entry point of the application. It parses the command-line arguments, evaluates the expression using the `Calculator` class, and prints the result.
*   `pkg/calculator.py`: Contains the `Calculator` class, which is responsible for evaluating mathematical expressions.
*   `pkg/render.py`: Contains the `render` function, which formats the output of the calculation.
*   `tests.py`: Contains unit tests for the `Calculator` class.

## Running Tests

To run the tests, execute:

```bash
python tests.py
```

## Error Handling

The application handles errors such as invalid operators and insufficient operands. If an error occurs, an error message is printed to the console.