use std::collections::HashSet;
use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let n: usize = words.next().unwrap().parse().unwrap();
    let a: HashSet<i32> = (0..n).map(|_| words.next().unwrap().parse().unwrap()).collect();
    let m: usize = words.next().unwrap().parse().unwrap();
    let b: HashSet<i32> = (0..m).map(|_| words.next().unwrap().parse().unwrap()).collect();
    println!("a {}", a.len());
    println!("both {}", a.intersection(&b).count());
    println!("either {}", a.union(&b).count());
}
