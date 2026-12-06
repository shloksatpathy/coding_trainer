**Learn · if / else if / else**

The condition has no parentheses, the body is in braces. Conditions are checked top to bottom and only the first true branch runs. Compare with `== != < <= > >=`; combine with `&&` (and), `||` (or), `!` (not). In Rust `if` is also an expression that gives a value.

```rust
if t < 0 {
    println!("freezing");
} else if t < 20 {
    println!("mild");
} else {
    println!("warm");
}
```
