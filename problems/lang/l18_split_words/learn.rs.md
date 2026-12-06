**Learn · lines and split_whitespace**

`input.lines()` goes through the input line by line; `.next().unwrap()` takes the first. `line.split_whitespace()` cuts on any amount of spaces, ignoring spaces at the start and end; `.collect::<Vec<_>>()` gathers the words, and `.rev()` goes backwards.

```rust
let line = input.lines().next().unwrap();
let words: Vec<&str> = line.split_whitespace().collect();
println!("{} first={}", words.len(), words[0]);
let back: Vec<&str> = words.iter().rev().cloned().collect();
println!("{}", back.join(" "));
```
