**Learn · functions**

A function is defined with its return type, name and typed parameters. `void` means it returns nothing. It must be defined (or declared) above the place that calls it.

```c
int twice(int v) {
    return 2 * v;
}

void shout(const char *text, int v) {
    printf("%s! %d\n", text, v);
}

int main(void) {
    shout("hey", twice(21));  // hey! 42
    return 0;
}
```
