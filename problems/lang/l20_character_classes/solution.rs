use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let s = input.lines().next().unwrap();
    let (mut letters, mut digits, mut spaces, mut other) = (0, 0, 0, 0);
    for c in s.chars() {
        if c.is_ascii_alphabetic() {
            letters += 1;
        } else if c.is_ascii_digit() {
            digits += 1;
        } else if c == ' ' {
            spaces += 1;
        } else {
            other += 1;
        }
    }
    println!("letters {} digits {} spaces {} other {}", letters, digits, spaces, other);
    println!("{}", s.to_ascii_uppercase());
}
