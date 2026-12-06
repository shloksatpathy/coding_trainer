**Learn · closures and `fn` pointers**

A closure `|x| x + 1` is a function without a name. A closure that captures nothing can be stored as a plain function pointer of type `fn(i64) -> i64`, so the branches of a `match` can all give one.

```rust
let op: fn(i64) -> i64 = match name {
    "up" => |x| x + 1,
    _ => |x| x - 1,
};
println!("{}", op(10));   // 11 for "up"
```
