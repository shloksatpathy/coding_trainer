**Learn · reading in a loop, break, continue**

`sys.stdin.read().split()` gives all the words of the input, line breaks included; `for` goes through them. `continue` jumps to the next round at once; `break` leaves the loop.

```python
import sys

evens = 0
for word in sys.stdin.read().split():
    x = int(word)
    if x == -1:
        break  # stop marker
    if x % 2 != 0:
        continue  # skip odd numbers
    evens += 1
print(evens)
```

With `2 3 4 -1 6` it prints `2`.
