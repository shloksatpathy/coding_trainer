#include <algorithm>
#include <iostream>
#include <vector>

int main() {
    int n;
    std::cin >> n;
    std::vector<int> v(n);
    for (int &x : v) std::cin >> x;
    for (int i = 0; i < n; i++) {
        std::cout << v[i] << ":" << (v[i] % 2 == 0 ? "even" : "odd") << (i < n - 1 ? " " : "\n");
    }
    bool all_positive = std::all_of(v.begin(), v.end(), [](int x) { return x > 0; });
    bool any_zero = std::any_of(v.begin(), v.end(), [](int x) { return x == 0; });
    std::cout << "all positive: " << (all_positive ? "yes" : "no") << "\n";
    std::cout << "any zero: " << (any_zero ? "yes" : "no") << "\n";
}
