**Learn · Result**

`text.parse::<i64>()` returns a `Result`: `Ok(value)` or `Err(error)`. Open it with `match` (or `if let Ok(v) = ...`); nothing crashes unless you call `.unwrap()` on an `Err`.

```rust
match word.parse::<i64>() {
    Ok(v) => println!("ok: {}", v),
    Err(_) => println!("bad: {}", word),
}
```
