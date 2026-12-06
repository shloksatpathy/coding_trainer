use std::collections::HashMap;
use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let n: usize = words.next().unwrap().parse().unwrap();
    let mut m: HashMap<&str, i64> = HashMap::new();
    for _ in 0..n {
        let k = words.next().unwrap();
        let v: i64 = words.next().unwrap().parse().unwrap();
        m.insert(k, v);
    }
    let q: usize = words.next().unwrap().parse().unwrap();
    for _ in 0..q {
        match m.get(words.next().unwrap()) {
            Some(v) => println!("{}", v),
            None => println!("none"),
        }
    }
}
