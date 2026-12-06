**Learn · chars and building a String**

`for c in s.chars()` gives one `char` at a time; a character literal uses single quotes (`'-'`). Build the result with `String::new()` and `.push(c)`. A conditional `if ... { x } else { y }` is an expression. The two characters from the second line: `line.split_whitespace()` then `.chars().next().unwrap()`.

```rust
let s = "a-b-c";
let mut out = String::new();
let mut dashes = 0;
for c in s.chars() {
    if c == '-' {
        out.push('_');
        dashes += 1;
    } else {
        out.push(c);
    }
}
println!("{} {}", out, dashes);   // a_b_c 2
```
