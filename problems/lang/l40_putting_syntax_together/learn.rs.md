**Learn · all the tools of Rust**

You have the pieces: `BTreeMap<String, i64>` (L26) keeps the items sorted by name, `*m.entry(name).or_insert(0) += qty` adds (L26), `m.get(name)` is an `Option` for a missing item (L27), and `input.lines()` reads commands (L18). Put them together.

```rust
let mut stock: BTreeMap<String, i64> = BTreeMap::new();
*stock.entry("apple".to_string()).or_insert(0) += 5;
let have = stock.get("pear").copied().unwrap_or(0);
```
