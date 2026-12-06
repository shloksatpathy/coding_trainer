use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let a: i32 = words.next().unwrap().parse().unwrap();
    let b: i32 = words.next().unwrap().parse().unwrap();
    let s: usize = words.next().unwrap().parse().unwrap();
    let up: Vec<String> = (a..=b).step_by(s).map(|i| i.to_string()).collect();
    println!("{}", up.join(" "));
    let down: Vec<String> = (a..=b).rev().step_by(s).map(|i| i.to_string()).collect();
    println!("{}", down.join(" "));
}
