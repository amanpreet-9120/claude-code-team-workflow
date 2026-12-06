# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

Kestrel Supply: a small Python shop for a fictional outdoor-gear retailer.

## Tests

```
python3 -m unittest discover -s tests -t .
```

## Team rules

1. Prices are in USD, rounded to 2 decimal places.
2. Every new function needs a unit test in `tests/`.
