#include <algorithm>
#include <iostream>
#include <utility>

std::pair<int, int> min_max(int a, int b, int c) {
    return {std::min({a, b, c}), std::max({a, b, c})};
}

int main() {
    int a, b, c;
    std::cin >> a >> b >> c;
    auto [lo, hi] = min_max(a, b, c);
    std::cout << "min " << lo << " max " << hi << "\n";
}
