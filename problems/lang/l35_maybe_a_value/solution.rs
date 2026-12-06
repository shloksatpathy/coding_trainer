use std::io::Read;

fn find_index(a: &[i32], target: i32) -> Option<usize> {
    for (i, &x) in a.iter().enumerate() {
        if x == target {
            return Some(i);
        }
    }
    None
}

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let v: Vec<i32> = input.split_whitespace().map(|w| w.parse().unwrap()).collect();
    let n = v[0] as usize;
    match find_index(&v[1..=n], v[n + 1]) {
        Some(i) => println!("found at {}", i),
        None => println!("not found"),
    }
}
