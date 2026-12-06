**Learn · for with ranges**

`start..end` excludes `end`, `start..=end` includes it; `.step_by(n)` steps; `.rev()` goes backwards. `collect::<Vec<_>>()` gathers items and `join(",")` glues text items together.

```rust
let up: Vec<String> = (2..=11).step_by(3).map(|i| i.to_string()).collect();
println!("{}", up.join(","));
let down: Vec<String> = (2..=11).rev().step_by(3).map(|i| i.to_string()).collect();
println!("{}", down.join(","));
```

This prints `2,5,8,11` and then `11,8,5,2`.
