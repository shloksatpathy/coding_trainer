use std::io::Read;

fn is_prime(k: i32) -> bool {
    if k < 2 {
        return false;
    }
    let mut d = 2;
    while d * d <= k {
        if k % d == 0 {
            return false;
        }
        d += 1;
    }
    true
}

fn next_prime(n: i32) -> i32 {
    let mut k = n + 1;
    while !is_prime(k) {
        k += 1;
    }
    k
}

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let n: i32 = input.trim().parse().unwrap();
    println!("{}", next_prime(n));
}
