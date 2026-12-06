use std::io::Read;

struct Point {
    x: i32,
    y: i32,
}

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<i32> = input.split_whitespace().map(|w| w.parse().unwrap()).collect();
    let a = Point { x: v[0], y: v[1] };
    let b = Point { x: v[2], y: v[3] };
    let (dx, dy) = (a.x - b.x, a.y - b.y);
    println!("dist2 {}", dx * dx + dy * dy);
    println!("mid {:.1} {:.1}", (a.x + b.x) as f64 / 2.0, (a.y + b.y) as f64 / 2.0);
}
