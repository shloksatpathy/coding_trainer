use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut lines = input.lines();
    let s = lines.next().unwrap();
    let mut pair = lines.next().unwrap().split_whitespace();
    let a = pair.next().unwrap().chars().next().unwrap();
    let b = pair.next().unwrap().chars().next().unwrap();
    let mut out = String::new();
    let mut count = 0;
    for c in s.chars() {
        if c == a {
            out.push(b);
            count += 1;
        } else {
            out.push(c);
        }
    }
    println!("{}", out);
    println!("count {}", count);
}
