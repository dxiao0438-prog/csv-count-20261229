import os


def count_fields(line):
    if 34 not in line:
        return line.count(44) + 1
    fields = 1
    inside = False
    i = 0
    n = len(line)
    while i < n:
        c = line[i]
        if c == 34:  # double quote
            if inside and i + 1 < n and line[i + 1] == 34:
                i += 2
                continue
            inside = not inside
        elif c == 44 and not inside:  # comma outside quotes
            fields += 1
        i += 1
    return fields


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    name = names[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = "\n".join(str(count_fields(line)) for line in lines)
    if lines:
        out += "\n"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + ".out"), "w", encoding="ascii", newline="\n") as f:
        f.write(out)


if __name__ == "__main__":
    main()
