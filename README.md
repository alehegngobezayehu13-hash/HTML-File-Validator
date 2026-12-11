# HTML File Validator

A command-line program that checks whether an HTML file follows a fixed set
of  rules. The tokenizer and the stack are written by hand, using
only basic string and file operations.

## Requirements

Python

## Usage

```
python main.py path/to/file.html
```

On success it prints:

```
Valid HTML under the assignment rules
```

On failure it prints the first problem and its line number, then exits with
code 1:

```
Line 8: Expected </em>, found </p>
Line 3: <div> was never closed
```

If the file cannot be opened or read (missing, a directory, no permission,
not valid UTF-8), a clear error message is printed instead.

## Project structure

```
main.py        command-line entry point and file reading
stack.py       array-based Stack
tokenizer.py   HTML source -> tokens
validator.py   token stream -> nesting and structure checks
samples/       valid and invalid test files
```

## Sample files

| File | Expected result |
|---|---|
| valid.html | Valid HTML under the assignment rules |
| wrong_order.html | Expected </em>, found </p> |
| unclosed.html | <div> was never closed  |

Run any of them with `python main.py samples/<name>.html`.