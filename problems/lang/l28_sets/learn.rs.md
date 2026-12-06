**Learn · HashSet**

`HashSet<i32>` holds each value once: `s.insert(x)` adds, `s.contains(&x)` tests, `s.len()` counts. `a.intersection(&b)` and `a.union(&b)` give iterators; `.count()` counts them.

```rust
use std::collections::HashSet;

let a: HashSet<i32> = [1, 2, 2, 3].into_iter().collect();
let b: HashSet<i32> = [3, 4].into_iter().collect();
println!("{} {} {}", a.len(), a.intersection(&b).count(), a.union(&b).count());   // 3 1 4
```
