# Tools

[Русский](README.md) | **English**

Python 3, no dependencies. Save each valid v4 dump to its own file; do not mix the output of several commands. `python3 tools/compare_dumps.py baseline.txt current.txt`. It checks the signature, that all 240 addresses are present, that there are no duplicates and no obvious errors. Tests: `python3 -m unittest discover -s tools`. Test values are synthetic, not hardware results.
