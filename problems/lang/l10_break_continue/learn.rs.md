**Learn · for over items, break, continue**

`for word in input.split_whitespace()` goes through every word of the input, line breaks included. `continue` jumps to the next round at once; `break` leaves the loop.

```rust
let mut evens = 0;
for word in input.split_whitespace() {
    let x: i32 = word.parse().unwrap();
    if x == -1 {
        break; // stop marker
    }
    if x % 2 != 0 {
        continue; // skip odd numbers
    }
    evens += 1;
}
println!("{}", evens);
```

With `2 3 4 -1 6` it prints `2`.
