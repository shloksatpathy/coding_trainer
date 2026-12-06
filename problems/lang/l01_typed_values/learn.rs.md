**Learn · variables, parsing and println!**

`let` declares a variable; the type is inferred or written after a colon. Text from the input is turned into numbers with `.parse()`, and the target type tells it what to parse. `println!` fills `{}` with values; `{:.1}` shows 1 decimal.

```rust
let mut words = input.split_whitespace();
let city = words.next().unwrap();
let year: i32 = words.next().unwrap().parse().unwrap();
let rate: f64 = words.next().unwrap().parse().unwrap();
println!("{} in {}: {:.1}%", city, year, rate);
```

With the input `Oslo 2024 3.26` this prints `Oslo in 2024: 3.3%`.
