#include <iostream>
#include <vector>

int main() {
    int n;
    std::cin >> n;
    std::vector<int> v(n);
    long long sum = 0;
    int best = 0;
    for (int i = 0; i < n; i++) {
        std::cin >> v[i];
        sum += v[i];
        if (v[i] > v[best]) best = i;
    }
    std::cout << "max " << v[best] << " at " << best << "\n";
    std::cout << "running";
    long long total = 0;
    for (int i = 0; i < n; i++) {
        total += v[i];
        std::cout << " " << total;
    }
    std::cout << "\n";
    int above = 0;
    for (int i = 0; i < n; i++) {
        if (static_cast<long long>(v[i]) * n > sum) above++;
    }
    std::cout << "above " << above << "\n";
}
