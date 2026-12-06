use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut kept = 0;
    let mut sum: i64 = 0;
    for word in input.split_whitespace() {
        let x: i64 = word.parse().unwrap();
        if x == 0 || x > 100 {
            break;
        }
        if x < 0 {
            continue;
        }
        kept += 1;
        sum += x;
    }
    println!("kept {} sum {}", kept, sum);
}
