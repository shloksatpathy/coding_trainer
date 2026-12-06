use std::io::Read;

struct Rect {
    w: i32,
    h: i32,
}

impl Rect {
    fn new(w: i32, h: i32) -> Self {
        Rect { w, h }
    }

    fn area(&self) -> i32 {
        self.w * self.h
    }

    fn perimeter(&self) -> i32 {
        2 * (self.w + self.h)
    }

    fn is_square(&self) -> bool {
        self.w == self.h
    }
}

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<i32> = input.split_whitespace().map(|w| w.parse().unwrap()).collect();
    let r = Rect::new(v[0], v[1]);
    println!("area {}", r.area());
    println!("perimeter {}", r.perimeter());
    println!("square {}", if r.is_square() { "yes" } else { "no" });
}
