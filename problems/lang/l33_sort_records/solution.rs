use std::io::Read;

struct Person {
    name: String,
    age: i32,
}

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let n: usize = words.next().unwrap().parse().unwrap();
    let mut people: Vec<Person> = Vec::new();
    for _ in 0..n {
        let name = words.next().unwrap().to_string();
        let age: i32 = words.next().unwrap().parse().unwrap();
        people.push(Person { name, age });
    }
    people.sort_by_key(|p| (p.age, p.name.clone()));
    for p in &people {
        println!("{} {}", p.name, p.age);
    }
}
