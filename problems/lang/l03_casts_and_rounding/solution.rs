use std::io::Read;

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let x: f64 = input.trim().parse().unwrap();
    println!("truncated {}", x as i64);
    println!("rounded {}", x.round() as i64);
    println!("floor {}", x.floor() as i64);
    println!("ceil {}", x.ceil() as i64);
    println!("squared {:.2}", x * x);
}
