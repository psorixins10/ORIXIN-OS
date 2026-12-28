# Kernel library

Freestanding string routines and a `printf`-style formatter.

## Testing

`tests/unit/test_format.c` covers conversions, width and truncation.

## Limitations

`string.c` has no tests; `%p` and `NULL` strings are not covered.
