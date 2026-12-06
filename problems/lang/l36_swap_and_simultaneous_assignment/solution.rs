use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let n: usize = words.next().unwrap().parse().unwrap();
    let mut x: i64 = words.next().unwrap().parse().unwrap();
    let mut y: i64 = words.next().unwrap().parse().unwrap();
    let (mut a, mut b): (i64, i64) = (0, 1);
    for _ in 0..n {
        (a, b) = (b, a + b);
    }
    println!("fib {}", a);
    std::mem::swap(&mut x, &mut y);
    println!("swapped {} {}", x, y);
}
