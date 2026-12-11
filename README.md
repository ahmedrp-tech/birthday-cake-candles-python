# Birthday cake candles

A small Python script that answers the candle question in three parts: how tall the tallest candle is, how many candles share that height, and whether the row of candles reads the same from both ends.

Written while working through basic algorithm exercises; the symmetry check is an addition on top of the usual tallest-candle count.

## What it does

| Function | Returns |
| --- | --- |
| `max_(candles)` | The tallest height, by a single pass |
| `count_(candles, task)` | How many candles equal a given height |
| `BirthDayCakeCandle(candles)` | All three answers: tallest height, how many share it, and whether the list is a palindrome (odd lengths check that the middle candle is the tallest) |

The script ends with a hard-coded example and three `print` calls:

```python
candles = [4, 4, 2, 1]
the_tallest_can, num_of_tallest_candles, symmetric = BirthDayCakeCandle(candles)
```

```text
the_tallest_candles -> 4
num _of_them -> 2
symmetric -> False
```

## Run it

```bash
python Algo.py
```

To try another input, edit the `candles` list at the bottom of the file; the functions themselves take any list of non-negative integers.

## Notes

- No input handling and no tests: this is a single exercise, kept as it was written.
- Each function is a linear pass, so the whole thing is O(n) with O(n) extra memory only for the slice used in the symmetry check.
