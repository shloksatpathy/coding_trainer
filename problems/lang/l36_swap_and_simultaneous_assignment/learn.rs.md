**Learn · destructuring assignment and `mem::swap`**

`std::mem::swap(&mut a, &mut b)` swaps two variables. A tuple on the left of `=` assigns both at once from the old values: `(a, b) = (b, a + b);` (Rust 1.59 or newer).

```rust
let (mut a, mut b): (i64, i64) = (1, 2);
std::mem::swap(&mut a, &mut b);  // a = 2, b = 1
(a, b) = (b, a + b);             // a = 1, b = 3
```
