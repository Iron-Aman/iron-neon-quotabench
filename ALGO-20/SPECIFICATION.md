# ALGO-20 v1

Replace only the 20 stub bodies. Keep names, parameters and docstrings unchanged. Work in this order.

1. sorting.py — four ascending sorting algorithms
2. lookup.py — first match, lower and upper bounds, occurrence count
3. arithmetic.py — GCD, LCM, Fibonacci and primality
4. sequences.py — prefix sums, deduplication, maximum subarray and rotation
5. text_ops.py — reverse, palindrome, unique character and run encoding

Each docstring specifies the required algorithm. Inputs are valid. Lists contain integers. Arithmetic inputs are nonnegative integers. Text comparisons are case-sensitive by Unicode code point, including spaces. Indices start at zero. Never mutate inputs. Return a fresh list for list results.

Use plain Python 3 with no imports, new top-level declarations, hardcoded examples or equivalent built-in shortcuts such as sorted, sort, index, count, reversed or reverse slicing. Ordinary list copying, slicing for rotation and merge splits, len, range, enumerate, min, max and basic collection operations are allowed. A local merge helper is allowed.

Run from this folder with the exact command below. There are ten fixed tests per function.

    python3 -B -m unittest discover -s tests -q
