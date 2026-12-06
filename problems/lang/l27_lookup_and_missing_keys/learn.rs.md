**Learn · HashMap and Option**

`m.insert(key, value)` stores or overwrites. `m.get(key)` returns an `Option` (`Some(&value)` or `None`); open it with `match` or `if let`.

```rust
use std::collections::HashMap;

let mut m: HashMap<&str, i32> = HashMap::new();
m.insert("bob", 27);
match m.get("dan") {
    Some(v) => println!("{}", v),
    None => println!("none"),
}
```
