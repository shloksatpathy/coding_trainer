**Learn · &str and slices**

Rust strings are UTF-8 text, so you cannot index them by number directly. For ASCII text, `s.as_bytes()[i] as char` reads one character, `s.len()` is the length in bytes, and a slice `&s[a..b]` cuts out a part (`b` excluded). `s.chars().next()` and `s.chars().last()` also work.

```rust
let s = "planet";
println!("{} {}", s.as_bytes()[0] as char, s.chars().last().unwrap()); // p t
println!("{}", &s[1..s.len() - 1]);                                     // lane
```
