#include <iostream>
#include <tuple>
#include <utility>

int main() {
    int n;
    long long x, y;
    std::cin >> n >> x >> y;
    long long a = 0, b = 1;
    for (int i = 0; i < n; i++) {
        std::tie(a, b) = std::make_pair(b, a + b);
    }
    std::cout << "fib " << a << "\n";
    std::swap(x, y);
    std::cout << "swapped " << x << " " << y << "\n";
}
