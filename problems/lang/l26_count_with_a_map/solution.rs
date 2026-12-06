use std::collections::BTreeMap;
use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut m: BTreeMap<&str, i32> = BTreeMap::new();
    for w in input.split_whitespace().skip(1) {
        *m.entry(w).or_insert(0) += 1;
    }
    for (word, count) in &m {
        println!("{} {}", word, count);
    }
}
