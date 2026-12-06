use std::io::Read;

#[derive(Clone, Copy)]
enum Dir {
    North,
    East,
    South,
    West,
}

fn turn_right(d: Dir) -> Dir {
    match d {
        Dir::North => Dir::East,
        Dir::East => Dir::South,
        Dir::South => Dir::West,
        Dir::West => Dir::North,
    }
}

fn main() {
    let mut input = String::new();
    std::io::stdin().read_to_string(&mut input).unwrap();
    let mut words = input.split_whitespace();
    let n: usize = words.next().unwrap().parse().unwrap();
    let (mut x, mut y) = (0i32, 0i32);
    let mut d = Dir::North;
    for _ in 0..n {
        match words.next().unwrap() {
            "L" => {
                for _ in 0..3 {
                    d = turn_right(d);
                }
            }
            "R" => d = turn_right(d),
            _ => {
                let k: i32 = words.next().unwrap().parse().unwrap();
                match d {
                    Dir::North => y += k,
                    Dir::East => x += k,
                    Dir::South => y -= k,
                    Dir::West => x -= k,
                }
            }
        }
    }
    let name = match d {
        Dir::North => "N",
        Dir::East => "E",
        Dir::South => "S",
        Dir::West => "W",
    };
    println!("{} {} {}", x, y, name);
}
