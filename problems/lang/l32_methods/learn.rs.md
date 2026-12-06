**Learn · impl**

Methods are written in an `impl` block for the type; the first parameter is `&self` (read the value), and you call `b.volume(4)`. `Self` is the type itself, handy for a constructor named `new`.

```rust
struct Boxy {
    w: i32,
    h: i32,
}

impl Boxy {
    fn new(w: i32, h: i32) -> Self {
        Boxy { w, h }
    }

    fn volume(&self, depth: i32) -> i32 {
        self.w * self.h * depth
    }
}

// Boxy::new(2, 3).volume(4) is 24
```
