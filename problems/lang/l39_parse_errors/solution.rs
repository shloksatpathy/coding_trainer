use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut sum: i64 = 0;
    let mut invalid = 0;
    for word in input.split_whitespace().skip(1) {
        match word.parse::<i64>() {
            Ok(v) => sum += v,
            Err(_) => invalid += 1,
        }
    }
    println!("sum {} invalid {}", sum, invalid);
}
