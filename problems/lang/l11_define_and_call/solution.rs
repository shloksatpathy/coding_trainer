use std::io::Read;

fn clamp(x: i32, lo: i32, hi: i32) -> i32 {
    if x < lo {
        return lo;
    }
    if x > hi {
        return hi;
    }
    x
}

fn show(label: &str, value: i32) {
    println!("{}: {}", label, value);
}

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<i32> = input.split_whitespace().map(|w| w.parse().unwrap()).collect();
    show("input", v[0]);
    show("clamped", clamp(v[0], v[1], v[2]));
}
