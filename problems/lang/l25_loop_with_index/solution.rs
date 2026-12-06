use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<i64> = input.split_whitespace().skip(1).map(|w| w.parse().unwrap()).collect();
    let n = v.len() as i64;
    let max = *v.iter().max().unwrap();
    let best = v.iter().position(|&x| x == max).unwrap();
    println!("max {} at {}", max, best);
    let mut total = 0;
    let mut running = String::from("running");
    for x in &v {
        total += x;
        running.push_str(&format!(" {}", total));
    }
    println!("{}", running);
    let above = v.iter().filter(|&&x| x * n > total).count();
    println!("above {}", above);
}
