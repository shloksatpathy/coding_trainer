**Learn · BTreeMap of Vec**

`m.entry(key).or_default()` gives a mutable reference to the value for the key, creating an empty one when it is missing, so `.push(x)` groups. A `BTreeMap` goes through its keys in increasing order.

```rust
use std::collections::BTreeMap;

let mut g: BTreeMap<usize, Vec<&str>> = BTreeMap::new();
g.entry(4).or_default().push("moon");
g.entry(4).or_default().push("tree");
for (len, words) in &g {
    println!("{}: {}", len, words.len());   // 4: 2
}
```
