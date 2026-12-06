use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut lines = input.lines();
    let q: usize = lines.next().unwrap().trim().parse().unwrap();
    let mut v: Vec<i64> = Vec::new();
    for _ in 0..q {
        let parts: Vec<&str> = lines.next().unwrap().split_whitespace().collect();
        if parts[0] == "push" {
            v.push(parts[1].parse().unwrap());
        } else if parts[0] == "pop" {
            match v.pop() {
                Some(x) => println!("{}", x),
                None => println!("empty"),
            }
        } else {
            match v.last() {
                Some(x) => println!("{}", x),
                None => println!("empty"),
            }
        }
    }
}
