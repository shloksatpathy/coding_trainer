**Learn · Vec**

`Vec<i64>` is a growable list, indexed from 0, with `v.len()`. `v.iter()` goes through the items, `.sum::<i64>()` adds them and `.max()` gives an `Option` (use `.unwrap()`). Index with `v[i]`, where `i` must be a `usize`.

```rust
let v: Vec<i64> = input.split_whitespace().skip(1).map(|w| w.parse().unwrap()).collect();
for i in (0..v.len()).rev() {
    print!("{} ", v[i]);
}
println!();
```
