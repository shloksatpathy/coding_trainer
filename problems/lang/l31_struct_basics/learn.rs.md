**Learn · struct**

A `struct` groups named fields; create a value by naming the fields: `Size { w: 3, h: 4 }`. Read or change fields with `.`; a changed value must be `let mut`. `#[derive(Debug)]` lets `{:?}` print it.

```rust
struct Size {
    w: i32,
    h: i32,
}

fn main() {
    let mut s = Size { w: 3, h: 4 };
    s.h += 1;
    println!("{}", s.w * s.h);   // 15
}
```
