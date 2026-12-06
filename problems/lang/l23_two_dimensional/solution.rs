use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let g: Vec<Vec<i64>> = input
        .lines()
        .skip(1)
        .map(|l| l.split_whitespace().map(|w| w.parse().unwrap()).collect())
        .collect();
    for j in 0..g[0].len() {
        let col: Vec<String> = g.iter().map(|row| row[j].to_string()).collect();
        println!("{}", col.join(" "));
    }
}
