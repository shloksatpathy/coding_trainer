**Learn · bool**

`bool` is a built-in type with `true` and `false`, and comparisons like `v < 10` already give one. Functions may call each other in any order. A `while` loop with `i * i <= k` is a common way to stop early.

```rust
fn is_small(v: i32) -> bool {
    v < 10
}

fn main() {
    println!("{}", is_small(3)); // true
}
```
