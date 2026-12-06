use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let name = words.next().unwrap();
    let age: i32 = words.next().unwrap().parse().unwrap();
    let height: f64 = words.next().unwrap().parse().unwrap();
    println!("{} is {} years old and {:.2} m tall", name, age, height);
}
