**Learn · operators and `as`**

`+ - * / %` work on numbers of the same type. For whole numbers `/` drops the fraction (`7 / 2` is `3`) and `%` is the remainder. Rust never mixes types silently: convert with `as`, for example `x as f64`.

```rust
let (x, y): (i64, i64) = (7, 2);
println!("{} {} {:.2}", x / y, x % y, x as f64 / y as f64);
```

This prints `3 1 3.50`.
