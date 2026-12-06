#include <iostream>
#include <optional>
#include <vector>

std::optional<int> find_index(const std::vector<int> &v, int target) {
    for (int i = 0; i < (int)v.size(); i++)
        if (v[i] == target) return i;
    return std::nullopt;
}

int main() {
    int n, target;
    std::cin >> n;
    std::vector<int> v(n);
    for (int &x : v) std::cin >> x;
    std::cin >> target;
    auto r = find_index(v, target);
    if (r) std::cout << "found at " << *r << "\n";
    else std::cout << "not found\n";
}
