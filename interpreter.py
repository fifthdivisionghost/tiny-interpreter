"""A very small language: read the source, check it, then run it line by line."""

MATH = ("add", "sub", "mul", "div")
LIMIT = 10000


class TinySyntaxError(Exception):
    """Found while reading the program, before any line runs."""


class TinyRuntimeError(Exception):
    """Found while the program is running."""


def is_number(text):
    return text.lstrip("-").isdigit() and text.count("-") <= 1


def parse(source):
    """Return (steps, labels). Each step is (line_number, words)."""
    steps, labels = [], {}
    for number, line in enumerate(source.split("\n"), start=1):
        words = line.split("#")[0].split()
        if not words:
            continue
        command = words[0]
        if command == "label" and len(words) == 2:
            if words[1] in labels:
                raise TinySyntaxError(f"line {number}: label {words[1]} is used twice")
            labels[words[1]] = len(steps)
        elif is_valid(words):
            steps.append((number, words))
        else:
            raise TinySyntaxError(f"line {number}: cannot understand '{line.strip()}'")
    for number, words in steps:
        if "goto" in words and words[-1] not in labels:
            raise TinySyntaxError(f"line {number}: there is no label {words[-1]}")
    return steps, labels


def is_valid(words):
    command = words[0]
    if command == "set" or command in MATH:
        return len(words) == 3 and words[1].isidentifier()
    if command == "print":
        return len(words) >= 2
    if command == "goto":
        return len(words) == 2
    if command == "if":
        return len(words) == 6 and words[2] in ("<", ">", "==") and words[4] == "goto"
    return False


def value_of(word, memory):
    if is_number(word):
        return int(word)
    if word in memory:
        return memory[word]
    raise TinyRuntimeError(f"{word} has no value yet")


def calculate(command, a, b):
    if command == "add":
        return a + b
    if command == "sub":
        return a - b
    if command == "mul":
        return a * b
    if b == 0:
        raise TinyRuntimeError("cannot divide by zero")
    return a // b


def run(source):
    """Run a program. Return (printed_lines, memory)."""
    steps, labels = parse(source)
    memory, output = {}, []
    position = count = 0
    while position < len(steps):
        count += 1
        number, words = steps[position]
        position += 1
        try:
            if count > LIMIT:
                raise TinyRuntimeError("too many steps, is this an infinite loop?")
            command = words[0]
            if command == "set":
                memory[words[1]] = value_of(words[2], memory)
            elif command in MATH:
                memory[words[1]] = calculate(command, value_of(words[1], memory),
                                             value_of(words[2], memory))
            elif command == "print":
                output.append(" ".join(str(value_of(word, memory)) for word in words[1:]))
            elif command == "goto" or compare(words, memory):
                position = labels[words[-1]]
        except TinyRuntimeError as error:
            raise TinyRuntimeError(f"line {number}: {error}")
    return output, memory


def compare(words, memory):
    a, b = value_of(words[1], memory), value_of(words[3], memory)
    if words[2] == "<":
        return a < b
    if words[2] == ">":
        return a > b
    return a == b
