#include <iostream>

int main() {
    int x, kept = 0;
    long long sum = 0;
    while (std::cin >> x) {
        if (x == 0 || x > 100) break;
        if (x < 0) continue;
        kept++;
        sum += x;
    }
    std::cout << "kept " << kept << " sum " << sum << "\n";
}
