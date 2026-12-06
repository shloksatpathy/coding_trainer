use std::io::Read;

fn fib(n: u32) -> u32 {
    if n < 2 {
        return n;
    }
    fib(n - 1) + fib(n - 2)
}

fn digit_sum(m: u32) -> u32 {
    if m == 0 {
        return 0;
    }
    m % 10 + digit_sum(m / 10)
}

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let n: u32 = words.next().unwrap().parse().unwrap();
    let m: u32 = words.next().unwrap().parse().unwrap();
    println!("fib {}", fib(n));
    println!("digits {}", digit_sum(m));
}
