#include <algorithm>
#include <iostream>
#include <numeric>
#include <vector>

int main() {
    int n;
    std::cin >> n;
    std::vector<int> v(n);
    for (int i = 0; i < n; i++) std::cin >> v[i];
    for (int i = n - 1; i >= 0; i--) {
        std::cout << v[i] << (i > 0 ? " " : "\n");
    }
    std::cout << "sum " << std::accumulate(v.begin(), v.end(), 0) << "\n";
    std::cout << "max " << *std::max_element(v.begin(), v.end()) << "\n";
}
