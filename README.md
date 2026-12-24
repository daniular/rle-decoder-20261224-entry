# Fastest Run-Length Decoder in Python 3.13

Reads the single `/input/<id>.in` file (or `$MAKEFUN_INPUT_DIR`) and
writes the decoded string plus one LF to `/output/<id>.out`
(or `$MAKEFUN_OUTPUT_DIR`).

Method: no `re` import and no text decoding. Two C-speed
`bytes.translate` passes split the line into its letters (digits
deleted) and its counts (letters turned to spaces, then split);
`map(int, ...)` parses counts in C. Runs of up to 16 use precomputed
`bytes` objects (table built only for large inputs), larger counts use
one `bytes` multiplication, and a single `join` builds the answer.
