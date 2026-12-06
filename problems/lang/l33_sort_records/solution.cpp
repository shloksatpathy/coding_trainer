#include <algorithm>
#include <iostream>
#include <string>
#include <vector>

struct Person {
    std::string name;
    int age;
};

int main() {
    int n;
    std::cin >> n;
    std::vector<Person> people(n);
    for (auto &p : people) std::cin >> p.name >> p.age;
    std::sort(people.begin(), people.end(), [](const Person &a, const Person &b) {
        if (a.age != b.age) return a.age < b.age;
        return a.name < b.name;
    });
    for (auto &p : people) std::cout << p.name << " " << p.age << "\n";
}
