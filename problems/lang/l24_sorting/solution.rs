use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut v: Vec<i64> = input.split_whitespace().skip(1).map(|w| w.parse().unwrap()).collect();
    v.sort();
    let up: Vec<String> = v.iter().map(|x| x.to_string()).collect();
    println!("{}", up.join(" "));
    v.sort_by(|a, b| b.cmp(a));
    let down: Vec<String> = v.iter().map(|x| x.to_string()).collect();
    println!("{}", down.join(" "));
}
