# Fastest run-length decoder: no re import (its load costs more than the
# decode), no text decoding. Two C-speed bytes.translate passes split the
# line into its letters (digits deleted) and its counts (letters turned
# to spaces, then split); map(int, ...) parses the counts in C. Each run
# is a precomputed bytes object for counts up to 16 (the common case) or
# a single bytes multiplication above that, and one join builds the
# answer. The run table is only built for large inputs so a one-pair
# test does not pay for it. The trailing LF is written separately to
# avoid copying the whole answer just to append it.
from os import environ, listdir

input_dir = environ.get("MAKEFUN_INPUT_DIR", "/input")
output_dir = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name = listdir(input_dir)[0]
with open(input_dir + "/" + name, "rb") as f:
    data = f.read()

letters = data.translate(None, b"0123456789\n")
counts = map(int, data.translate(
    bytes.maketrans(b"abcdefghijklmnopqrstuvwxyz", b" " * 26), b"\n").split())

if len(data) > 4096:
    runs = [[]] * 97 + [[bytes([letter]) * n for n in range(17)]
                         for letter in range(97, 123)] + [[]] * 133
    answer = b"".join([runs[letter][count] if count < 17
                        else runs[letter][1] * count
                        for letter, count in zip(letters, counts)])
else:
    answer = b"".join([bytes([letter]) * count
                        for letter, count in zip(letters, counts)])

with open(output_dir + "/" + name[:-2] + "out", "wb") as f:
    f.write(answer)
    f.write(b"\n")
