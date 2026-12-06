**Learn · recursion**

A recursive function calls itself on a smaller input and stops at a *base case* that it answers directly. Without a base case it never ends.

```rust
fn power(base: i64, e: u32) -> i64 {
    if e == 0 {
        return 1; // base case
    }
    base * power(base, e - 1) // smaller problem
}
// power(2, 10) is 1024
```
