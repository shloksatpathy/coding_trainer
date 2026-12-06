**Learn · while and `mut`**

`while condition { ... }` repeats the body as long as the condition is true. A variable that changes must be declared `let mut`. `x += 2`, `x -= 1`, `x *= 3`, `x /= 2` are short forms of updating `x` (Rust has no `x++`).

```rust
let mut x: i64 = 100;
let mut count = 0;
while x > 1 {
    x /= 3;
    count += 1;
}
println!("{}", count);
```

This prints `4`.
