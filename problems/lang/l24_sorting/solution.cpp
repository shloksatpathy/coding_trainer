#include <algorithm>
#include <functional>
#include <iostream>
#include <vector>

int main() {
    int n;
    std::cin >> n;
    std::vector<int> v(n);
    for (int &x : v) std::cin >> x;
    std::sort(v.begin(), v.end());
    for (int i = 0; i < n; i++) std::cout << v[i] << (i < n - 1 ? " " : "\n");
    std::sort(v.begin(), v.end(), std::greater<int>());
    for (int i = 0; i < n; i++) std::cout << v[i] << (i < n - 1 ? " " : "\n");
}
