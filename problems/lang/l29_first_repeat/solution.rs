use std::collections::HashSet;
use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<i32> = input.split_whitespace().skip(1).map(|w| w.parse().unwrap()).collect();
    let mut seen = HashSet::new();
    for &x in &v {
        if !seen.insert(x) {
            println!("{}", x);
            return;
        }
    }
    println!("none");
}
