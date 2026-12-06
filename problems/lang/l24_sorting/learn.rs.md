**Learn · sort**

`v.sort()` sorts a `Vec` in place, ascending. For another order use `v.sort_by(|a, b| b.cmp(a))` (compare the other way round), or sort and then `v.reverse()`.

```rust
let mut v = vec![3, 1, 2];
v.sort();
println!("{:?}", v);   // [1, 2, 3]
v.reverse();
println!("{:?}", v);   // [3, 2, 1]
```
