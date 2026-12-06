use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let w = words.next().unwrap();
    let n: usize = words.next().unwrap().parse().unwrap();
    println!("{}", vec![w; n].join("-"));
    let back: String = w.chars().rev().collect();
    println!("{}", back);
}
