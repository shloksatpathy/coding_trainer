**Learn · char methods**

A `char` has `c.is_ascii_alphabetic()`, `c.is_ascii_digit()`, `c.is_whitespace()`, `c.is_ascii_uppercase()` and `c.to_ascii_lowercase()` / `to_ascii_uppercase()`. A whole string has `s.to_ascii_lowercase()` too.

```rust
let s = "R2-d2";
let up = s.chars().filter(|c| c.is_ascii_uppercase()).count();
println!("{} {}", s.to_ascii_lowercase(), up);   // r2-d2 1
```
