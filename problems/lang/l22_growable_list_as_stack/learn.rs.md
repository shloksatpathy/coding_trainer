**Learn · Vec as a stack**

`v.push(x)` adds at the end, `v.last()` gives an `Option` with the last item (`None` when empty), `v.pop()` removes and returns it as an `Option`. `match` or `if let Some(x) = ...` open an `Option`.

```rust
let mut v: Vec<i64> = Vec::new();
v.push(4);
if let Some(x) = v.last() {
    println!("{}", x);
}
match v.pop() {
    Some(x) => println!("popped {}", x),
    None => println!("empty"),
}
```
