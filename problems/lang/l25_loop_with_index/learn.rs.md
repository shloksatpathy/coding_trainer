**Learn · enumerate**

`for (i, x) in v.iter().enumerate()` gives the position and the value together. A running total is a `mut` variable updated inside the loop; `v.iter().position(|&x| x == target)` gives the position of the first match as an `Option`.

```rust
let v = vec![4, 2, 7];
for (i, x) in v.iter().enumerate() {
    println!("{} {}", i, x);
}
println!("{:?}", v.iter().position(|&x| x == 2));   // Some(1)
```
