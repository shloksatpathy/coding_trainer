**Learn · `&mut` parameters**

To let a function change the caller's variable, pass a mutable reference: `&mut x` at the call, `p: &mut i64` in the parameter, and `*p = ...` to store through it. The variable must be declared `let mut`.

```rust
fn min_max(a: i64, b: i64, lo: &mut i64, hi: &mut i64) {
    *lo = a.min(b);
    *hi = a.max(b);
}

fn main() {
    let (mut lo, mut hi) = (0, 0);
    min_max(9, 4, &mut lo, &mut hi);
    println!("{} {}", lo, hi); // 4 9
}
```
