use std::collections::BTreeMap;
use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut stock: BTreeMap<String, i64> = BTreeMap::new();
    for line in input.lines().skip(1) {
        let parts: Vec<&str> = line.split_whitespace().collect();
        let qty: i64 = parts[2].parse().unwrap();
        if parts[0] == "add" {
            *stock.entry(parts[1].to_string()).or_insert(0) += qty;
        } else if stock.get(parts[1]).copied().unwrap_or(0) < qty {
            println!("error: not enough {}", parts[1]);
        } else {
            *stock.get_mut(parts[1]).unwrap() -= qty;
        }
    }
    for (name, qty) in &stock {
        if *qty > 0 {
            println!("{} {}", name, qty);
        }
    }
    println!("total {}", stock.values().sum::<i64>());
}
