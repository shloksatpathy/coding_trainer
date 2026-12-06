use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let name = words.next().unwrap();
    let op: fn(i64) -> i64 = match name {
        "double" => |x| 2 * x,
        "square" => |x| x * x,
        _ => |x| -x,
    };
    let out: Vec<String> = words.skip(1).map(|w| op(w.parse().unwrap()).to_string()).collect();
    println!("{}", out.join(" "));
}
