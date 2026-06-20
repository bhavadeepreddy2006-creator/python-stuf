import os
import sys


class EmptyFileError(Exception):
    pass


def _read_file(filename):
    if not os.path.isfile(filename):
        raise FileNotFoundError(f"No such file: {filename}")

    with open(filename, "r", encoding="utf-8") as file:
        content = file.read()

    if len(content) == 0:
        raise EmptyFileError("File is empty")

    return content


def count_lines(filename):
    content = _read_file(filename)
    return len(content.splitlines())


def count_words(filename):
    content = _read_file(filename)
    return len(content.split())


def count_characters(filename):
    content = _read_file(filename)
    return len(content)


def analyze_log(filename):
    return {
        "lines": count_lines(filename),
        "words": count_words(filename),
        "characters": count_characters(filename),
    }


if __name__ == "__main__":
    if len(sys.argv) > 1:
        filename = sys.argv[1]
    else:
        try:
            filename = input().strip()
        except EOFError:
            filename = ""

    if not filename:
        sys.exit(1)

    stats = analyze_log(filename)
    print(f"Lines: {stats['lines']}")
    print(f"Words: {stats['words']}")
    print(f"Characters: {stats['characters']}")
