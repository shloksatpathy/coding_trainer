use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<i64> = input.split_whitespace().skip(1).map(|w| w.parse().unwrap()).collect();
    let back: Vec<String> = v.iter().rev().map(|x| x.to_string()).collect();
    println!("{}", back.join(" "));
    println!("sum {}", v.iter().sum::<i64>());
    println!("max {}", v.iter().max().unwrap());
}
