import sys
from itertools import groupby
import re


def write_line(output, indent, text):
    output.write(" " * indent + text + "\n")


def parse(code, output):
    indent = 0

    for symbol, group in groupby(code):
        count = sum(1 for _ in group)

        if symbol == "[":
            for _ in range(count):
                output.write("\n")
                write_line(output, indent, "Begin loop")
                indent += 4

        elif symbol == "]":
            for _ in range(count):
                indent -= 4
                write_line(output, indent, "Ended loop")
                output.write("\n")

        elif symbol == "<":
            write_line(output, indent, f"mov {count} left")
        elif symbol == ">":
            write_line(output, indent, f"mov {count} right")
        elif symbol == "+":
            write_line(output, indent, f"inc by {count}")
        elif symbol == "-":
            write_line(output, indent, f"minus by {count}")
        elif symbol == ",":
            write_line(output, indent, f"input {count} chars")
        elif symbol == ".":
            write_line(output, indent, "Output the char")


def transpile(code, output):
    output.write("import sys\n")
    output.write("j = 0\n")
    output.write("memory = [0] * 3000000\n")

    indent = 0
    i = 0

    while i < len(code):
        if code[i:i + 2] == "[]":
            write_line(output, indent, "while memory[j] != 0:")
            write_line(output, indent + 4, "pass")
            i += 2
            continue

        if code[i:i + 3] in ("[-]", "[+]"):
            write_line(output, indent, "memory[j] = 0  # Reset variable")
            i += 3
            continue

        symbol = code[i]

        if symbol == "[":
            write_line(output, indent, "while memory[j] != 0:")
            indent += 4
            i += 1
            continue

        if symbol == "]":
            indent -= 4
            i += 1
            continue

        # Count consecutive copies of the current command.
        end = i + 1
        while end < len(code) and code[end] == symbol:
            end += 1
        count = end - i

        if symbol == ">":
            write_line(output, indent, f"j += {count}")
        elif symbol == "<":
            write_line(output, indent, f"j -= {count}")
        elif symbol == "+":
            write_line(output, indent, f"memory[j] = (memory[j]+{count})%256")
        elif symbol == "-":
            write_line(output, indent, f"memory[j] = (memory[j]-{count})%256")
        elif symbol == ",":
            for _ in range(count):
                write_line(output, indent, "memory[j] = ord(sys.stdin.buffer.read(1))")
        elif symbol == ".":
            for _ in range(count):
                write_line(output, indent, 'print(chr(memory[j]), end="")')

        i = end


def memory_map(file, max_steps=1000000):
    namespace = {}
    steps = 0

    def trace(frame, event, arg):
        
            nonlocal steps

            if frame.f_globals is not namespace:
                return None

            if frame.f_globals is namespace:
                if event == "line":
                    steps += 1

                    if (steps > max_steps):
                        raise RuntimeError("Infinite loop encountered likely")

                
                if event in ("line", "return"):
                    j = namespace.get("j", 0)
                    if j < 0:
                        try:
                            raise RuntimeError("Negative index reached")
                        except RuntimeError as e:
                            print(e)

                    elif j >= 3000000:
                        raise RuntimeError("Pointer limit exceeded")
            return trace
    
    prev_trace = sys.gettrace()
    sys.settrace(trace)


    try:
        exec(compile(file.read(), file.name, "exec"), namespace)
    finally:
        sys.settrace(prev_trace)
    
    return namespace["memory"]

                    


    return namespace["memory"]
            

        


def main():
    source_path = sys.argv[1]

    with open(source_path, "r") as source:
        code = "".join(char for char in source.read() if char in "+-<>[],.")

    print("Starting to parse. Saving results in parsed.txt")
    with open("parsed.txt", "w") as parsed:
        parse(code, parsed)

    print("Starting transpiler")
    with open("converted.py", "w") as converted:
        transpile(code, converted)
    '''
    with open("converted.py", "r") as work_on, open("memory_map","w") as outfile:
        result = memory_map(work_on)
        outfile.write(str(result))                                                          #definitely this issue, but idk what
    '''

    print("Finish parsing.")


if __name__ == "__main__":
    main()