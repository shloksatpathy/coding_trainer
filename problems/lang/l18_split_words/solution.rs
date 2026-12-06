use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let line = input.lines().next().unwrap();
    let words: Vec<&str> = line.split_whitespace().collect();
    println!("{}", words.len());
    let back: Vec<&str> = words.iter().rev().cloned().collect();
    println!("{}", back.join(" "));
}
