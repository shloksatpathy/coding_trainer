use std::collections::BTreeMap;
use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut g: BTreeMap<usize, Vec<&str>> = BTreeMap::new();
    for w in input.split_whitespace().skip(1) {
        g.entry(w.len()).or_default().push(w);
    }
    for (len, words) in &g {
        println!("{}: {}", len, words.join(" "));
    }
}
