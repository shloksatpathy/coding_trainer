use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<i64> = input.split_whitespace().skip(1).map(|w| w.parse().unwrap()).collect();
    let labels: Vec<String> = v
        .iter()
        .map(|x| format!("{}:{}", x, if x % 2 == 0 { "even" } else { "odd" }))
        .collect();
    println!("{}", labels.join(" "));
    println!("all positive: {}", if v.iter().all(|&x| x > 0) { "yes" } else { "no" });
    println!("any zero: {}", if v.iter().any(|&x| x == 0) { "yes" } else { "no" });
}
