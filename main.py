import interpreter


def main():
    path = input("Program file: ").strip()
    try:
        with open(path, "r", encoding="utf-8") as file:
            source = file.read()
    except (OSError, UnicodeDecodeError):
        print(f"{path!r} could not be read.")
        return
    print()
    for number, line in enumerate(source.rstrip("\n").split("\n"), start=1):
        print(f"{number:>3} | {line}")
    print()
    try:
        output, memory = interpreter.run(source)
    except interpreter.TinySyntaxError as error:
        print(f"Syntax error, nothing was run. {error}")
    except interpreter.TinyRuntimeError as error:
        print(f"Runtime error. {error}")
    else:
        print("Output:", *output, sep="\n")
        print("\nMemory at the end:", memory)


if __name__ == "__main__":
    main()
