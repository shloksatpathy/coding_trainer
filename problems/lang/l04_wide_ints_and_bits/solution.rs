use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let n: i64 = words.next().unwrap().parse().unwrap();
    let k: i64 = words.next().unwrap().parse().unwrap();
    println!("square {}", n * n);
    println!("shifted {}", n << k);
    println!("and {}", n & k);
    println!("or {}", n | k);
    println!("xor {}", n ^ k);
    println!("half {}", n >> k);
}
