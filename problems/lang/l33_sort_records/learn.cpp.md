**Learn · sort with a lambda**

`std::sort` takes a lambda `[](const Person &a, const Person &b) { ... }` that returns true when `a` must come before `b`. `std::tie(a.age, a.name) < std::tie(b.age, b.name)` (from `<tuple>`) compares field by field.

```cpp
std::sort(people.begin(), people.end(), [](const Person &a, const Person &b) {
    if (a.age != b.age) return a.age < b.age;
    return a.name < b.name;
});
```
