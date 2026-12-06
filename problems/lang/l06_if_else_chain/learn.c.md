**Learn · if / else if / else**

The condition goes in parentheses, the body in braces. Conditions are checked top to bottom and only the first true branch runs. Compare with `== != < <= > >=`; combine with `&&` (and), `||` (or), `!` (not).

```c
if (t < 0) {
    printf("freezing\n");
} else if (t < 20) {
    printf("mild\n");
} else {
    printf("warm\n");
}
```
