use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let a: i64 = words.next().unwrap().parse().unwrap();
    let b: i64 = words.next().unwrap().parse().unwrap();
    println!("sum {}", a + b);
    println!("difference {}", a - b);
    println!("product {}", a * b);
    println!("quotient {}", a / b);
    println!("remainder {}", a % b);
    println!("ratio {:.3}", a as f64 / b as f64);
}
