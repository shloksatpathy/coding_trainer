**Learn · String, join and rev**

`vec![x; n]` makes `n` copies; `.join(sep)` glues strings with `sep` between. `s.chars().rev().collect::<String>()` reads the characters backwards and builds a new `String`. A `String` also grows with `push_str("...")`.

```rust
let copies = vec!["ab"; 3];
println!("{}", copies.join("+"));                            // ab+ab+ab
let back: String = "stop".chars().rev().collect();
println!("{}", back);                                        // pots
```
