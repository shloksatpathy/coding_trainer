**Learn · width and alignment in `format!`**

After a colon in `{}`: `<` left, `>` right, then the width, and `.2` for decimals: `{:>7.1}` is a decimal right-aligned in 7 characters with 1 decimal. (Text defaults to left, numbers to right.)

```rust
println!("[{:<6}][{:>4}][{:>7.1}]", "ab", 42, 3.14159);
```

This prints `[ab    ][  42][    3.1]`.
