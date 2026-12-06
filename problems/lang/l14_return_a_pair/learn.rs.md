**Learn · returning a tuple**

A tuple type is written `(i64, i64)`, a tuple value `(x, y)`, and `let (s, d) = ...` unpacks it. Fields can also be read as `t.0` and `t.1`.

```rust
fn sum_diff(a: i64, b: i64) -> (i64, i64) {
    (a + b, a - b)
}

fn main() {
    let (s, d) = sum_diff(9, 4);
    println!("{} {}", s, d); // 13 5
}
```
