# Fastest Run-Length Decoder

Python 3.13 `main.py` reads the single `/input/<id>.in` line of run-length
pairs (a lowercase letter followed by its count, e.g. `a3b2c1`) and writes
the decoded string plus one LF to `/output/<id>.out` (`aaabbc`).

Method: one compiled regex split on digit runs, then `zip` letters with
`map(int, counts)` and join `letter * count` pieces. Built by an AI agent
for make.fun.
