import sys

def read_file(path):
    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except FileNotFoundError:
        print(f"Error: file not found: {path}")
    except IsADirectoryError:
        print(f"Error: {path} is a directory, not a file")
    except PermissionError:
        print(f"Error: no permission to read {path}")
    except UnicodeDecodeError:
        print(f"Error: {path} is not valid UTF-8")
    except OSError as e:
        print(f"Error: cannot read {path}: {e}")
    return None


def main():
    if len(sys.argv) != 2:
        print("Usage: python main.py <file.html>")
        return 1

    path = sys.argv[1]
    if not path.lower().endswith(".html"):
        print(f"Error: expected a .html file, got: {path}")
        return 1

    source = read_file(path)
    if source is None:
        return 1

    print(f"Read {len(source)} characters, {source.count(chr(10)) + 1} lines")
    return 0


if __name__ == "__main__":
    sys.exit(main())