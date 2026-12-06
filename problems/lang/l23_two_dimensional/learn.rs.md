**Learn · Vec of Vec**

`Vec<Vec<i64>>` is a list of rows; `g[row][col]` reads a cell. Build it by collecting each line into a `Vec`. `g.len()` is the number of rows and `g[0].len()` the number of columns.

```rust
let g: Vec<Vec<i64>> = input
    .lines()
    .skip(1)
    .map(|l| l.split_whitespace().map(|w| w.parse().unwrap()).collect())
    .collect();
println!("{}", g[1][2]);   // the last number of a 2x3 input
```
