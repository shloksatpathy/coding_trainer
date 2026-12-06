**Learn · fn**

`fn name(parameter: type) -> return_type { ... }` defines a function. The last expression without a semicolon is the returned value (or write `return x;`). Without `-> type` the function returns nothing. Functions can be defined above or below `main`.

```rust
fn twice(v: i64) -> i64 {
    2 * v
}

fn shout(text: &str, v: i64) {
    println!("{}! {}", text, v);
}

fn main() {
    shout("hey", twice(21)); // hey! 42
}
```
