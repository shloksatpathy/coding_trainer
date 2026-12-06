**Learn · `if` as an expression, all and any**

`if cond { a } else { b }` is an expression, so it can be on the right of `let`. `v.iter().all(|&x| test)` and `v.iter().any(|&x| test)` test a whole list with a closure.

```rust
let size = if n > 9 { "big" } else { "small" };
let all_small = v.iter().all(|&x| x < 10);
let any_big = v.iter().any(|&x| x >= 10);
println!("{} {}", size, if all_small { "yes" } else { "no" });
```
