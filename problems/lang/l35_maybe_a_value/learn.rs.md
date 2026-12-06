**Learn · Option**

`Option<usize>` is either `Some(value)` or `None`. A function returns it when there might be no answer; the caller opens it with `match` or `if let`, so forgetting the empty case does not compile. `Iterator::position` already returns an `Option`.

```rust
fn index_of_even(a: &[i32]) -> Option<usize> {
    for (i, x) in a.iter().enumerate() {
        if x % 2 == 0 {
            return Some(i);
        }
    }
    None
}

// match index_of_even(&v) { Some(i) => ..., None => ... }
```
