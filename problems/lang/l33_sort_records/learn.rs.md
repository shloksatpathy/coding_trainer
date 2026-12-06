**Learn · sort_by_key**

`v.sort_by_key(|p| (p.age, p.name.clone()))` sorts by a tuple key (age first, then name). A key function that returns a reference cannot borrow from the item, so clone the `String`. `sort_by(|a, b| a.age.cmp(&b.age).then(a.name.cmp(&b.name)))` is the alternative.

```rust
let mut people = vec![("carl".to_string(), 30), ("ann".to_string(), 25)];
people.sort_by_key(|p| (p.1, p.0.clone()));
println!("{:?}", people);   // [("ann", 25), ("carl", 30)]
```
