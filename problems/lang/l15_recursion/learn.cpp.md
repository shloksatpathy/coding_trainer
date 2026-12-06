**Learn · recursion**

A recursive function calls itself on a smaller input and stops at a *base case* that it answers directly. Without a base case it never ends.

```cpp
int power(int base, int e) {
    if (e == 0) return 1;                // base case
    return base * power(base, e - 1);    // smaller problem
}
// power(2, 10) is 1024
```
