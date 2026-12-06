use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let name = words.next().unwrap();
    let n: i32 = words.next().unwrap().parse().unwrap();
    let x: f64 = words.next().unwrap().parse().unwrap();
    println!("{:<8}|{:>5}|{:>9.3}|", name, n, x);
}
