# Fastest run-length decoder: split the line into its letters and its
# counts with two C-level bytes.translate passes (digits become spaces
# to isolate the letters, letters become spaces to isolate the counts),
# then expand every run and join once. No regular expressions: loading
# re costs more than decoding a whole test.
import os
from _operator import mul

# Translate tables: one blanks the digits (and the final newline),
# the other blanks the letters.
DIGITS_TO_SPACE = bytes.maketrans(b"0123456789\n", b" " * 11)
LETTERS_TO_SPACE = bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26)


class Counts(dict):
    # Count strings up to 400 are pre-parsed once (a dict lookup in C
    # beats int() parsing for the short counts that fill most tests);
    # a rarer larger count falls back to int() through __missing__.
    def __missing__(self, key):
        return int(key)


COUNTS = Counts(zip(map(str.encode, map(str, range(1, 401))), range(1, 401)))


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(input_dir)[0]
    with open(input_dir + "/" + name, "rb") as handle:
        data = handle.read()
    letters = data.translate(DIGITS_TO_SPACE).split()
    counts = map(COUNTS.__getitem__, data.translate(LETTERS_TO_SPACE).split())
    answer = b"".join(map(mul, letters, counts)) + b"\n"
    with open(output_dir + "/" + name[:-3] + ".out", "wb") as handle:
        handle.write(answer)


main()
