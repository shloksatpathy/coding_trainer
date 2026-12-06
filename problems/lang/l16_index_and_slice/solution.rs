use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let w = input.trim();
    println!("first {}", w.as_bytes()[0] as char);
    println!("last {}", w.as_bytes()[w.len() - 1] as char);
    println!("middle {}", &w[1..w.len() - 1]);
    println!("length {}", w.len());
}
