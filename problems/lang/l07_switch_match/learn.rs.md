**Learn · match**

`match` compares a value against patterns, top to bottom; `|` joins alternatives and `_` catches everything else. It is an expression, and the compiler insists that every possible value is covered.

```rust
let word = match n {
    1 => "one",
    2 | 3 => "two or three",
    _ => "other",
};
println!("{}", word);
```
