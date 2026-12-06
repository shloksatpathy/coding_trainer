use std::io::Read;

fn divmod(a: i64, b: i64, q: &mut i64, r: &mut i64) {
    *q = a / b;
    *r = a % b;
}

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let a: i64 = words.next().unwrap().parse().unwrap();
    let b: i64 = words.next().unwrap().parse().unwrap();
    let (mut q, mut r) = (0, 0);
    divmod(a, b, &mut q, &mut r);
    println!("{} {}", q, r);
}
