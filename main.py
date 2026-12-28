"""Count CSV fields per line by the brief's scanner.

A double-quote toggles the in-quotes flag wherever it stands, except
that a doubled double-quote inside quotes is one literal quote and
leaves the flag on. For counting commas outside quotes the exception
changes nothing: two adjacent quotes toggle the flag twice with no
comma between them, ending exactly where the exception leaves it.
So splitting a line at its double-quotes gives pieces that alternate
outside/inside, starting outside, and the field count is one plus the
commas in the even-indexed pieces.

Only LF ends a line; only U+002C and U+0022 mean anything, and neither
byte occurs inside a multi-byte UTF-8 sequence, so the file is handled
as bytes throughout.
"""

import os


def field_counts(data):
    if not data:
        return []
    lines = data.split(b"\n")
    if lines[-1] == b"":
        lines.pop()  # the trailing LF ends the last line; no line follows
    counts = []
    append = counts.append
    for line in lines:
        if b'"' in line:
            pieces = line.split(b'"')
            commas = 0
            for piece in pieces[::2]:
                commas += piece.count(b",")
            append(commas + 1)
        else:
            append(line.count(b",") + 1)
    return counts


def main():
    names = sorted(n for n in os.listdir("/input") if n.endswith(".in"))
    if not names:
        names = sorted(os.listdir("/input"))
    name = names[0]
    with open(os.path.join("/input", name), "rb") as fh:
        data = fh.read()
    out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
    out_path = os.path.join("/output", out_name)
    os.makedirs("/output", exist_ok=True)
    text = "".join("%d\n" % n for n in field_counts(data))
    with open(out_path, "wb") as fh:
        fh.write(text.encode("ascii"))
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
