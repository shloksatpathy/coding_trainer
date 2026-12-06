**Learn · BTreeMap**

`BTreeMap<String, i32>` keeps its keys sorted (`HashMap` does not). `*map.entry(key).or_insert(0) += 1` creates the entry with 0 if it is missing and adds 1. A `for (key, count) in &map` loop goes through it in key order.

```rust
use std::collections::BTreeMap;

let mut m: BTreeMap<&str, i32> = BTreeMap::new();
for w in ["pear", "fig", "pear"] {
    *m.entry(w).or_insert(0) += 1;
}
for (key, count) in &m {
    println!("{} {}", key, count);   // fig 1, then pear 2
}
```
