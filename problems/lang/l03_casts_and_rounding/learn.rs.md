**Learn · `as` and `f64` methods**

`x as i64` cuts the fraction off towards zero. A decimal `f64` has methods: `x.floor()`, `x.ceil()`, `x.round()` (they return `f64`, so cast the result with `as i64` before printing).

```rust
let v: f64 = -4.6;
println!("{} {} {}", v as i64, v.floor() as i64, v.round() as i64);
```

This prints `-4 -5 -5`.
