use std::io::Read;

fn min_max(a: i32, b: i32, c: i32) -> (i32, i32) {
    (a.min(b).min(c), a.max(b).max(c))
}

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<i32> = input.split_whitespace().map(|w| w.parse().unwrap()).collect();
    let (lo, hi) = min_max(v[0], v[1], v[2]);
    println!("min {} max {}", lo, hi);
}
