**Learn · `i64` and bit operators**

`i32` holds about ±2·10^9; `i64` is 64 bits. Choose `i64` when numbers get large: in a debug build an overflow panics, in an optimized one it wraps silently. The bit operators are `&` AND, `|` OR, `^` XOR, `<<` and `>>` shifts.

```rust
let m: i64 = 3000000000;
println!("{} {} {}", m * m, m << 4, m & 6);
```

This prints `9000000000000000000 48000000000 0`.
