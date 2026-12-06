**Learn · index loops**

The classic `for (int i = 0; i < n; i++)` gives you the position `i` and `v[i]` the value. To remember the best so far, keep its position and update it when you find a better one.

```cpp
int best = 0;                       // position of the smallest so far
for (int i = 1; i < n; i++) {
    if (v[i] < v[best]) best = i;
}
std::cout << v[best] << " at " << best << "\n";
```
