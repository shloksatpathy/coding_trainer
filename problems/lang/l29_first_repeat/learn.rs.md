**Learn · HashSet::insert returns a bool**

`s.insert(x)` returns `true` when `x` was new and `false` when it was already there, so `if !s.insert(x)` finds a repeat. `Option` values like `Some(x)` and `None` can carry "found / not found".

```rust
let mut s = std::collections::HashSet::new();
for &x in &v {
    if !s.insert(x) {
        println!("repeat {}", x);
        break;
    }
}
```
