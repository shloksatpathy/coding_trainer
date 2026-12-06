**Learn · enum and match**

An `enum` lists the possible values; `match` over it must cover every one. Derive `Clone, Copy` to copy it freely. Enum values can also carry data (`Move(i32)`), and `match` opens it.

```rust
#[derive(Clone, Copy)]
enum Season {
    Winter,
    Spring,
    Summer,
    Autumn,
}

fn next(s: Season) -> Season {
    match s {
        Season::Winter => Season::Spring,
        Season::Spring => Season::Summer,
        Season::Summer => Season::Autumn,
        Season::Autumn => Season::Winter,
    }
}
```
