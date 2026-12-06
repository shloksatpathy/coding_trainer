#include <iostream>

int main() {
    long long n, k;
    std::cin >> n >> k;
    std::cout << "square " << n * n << "\n";
    std::cout << "shifted " << (n << k) << "\n";
    std::cout << "and " << (n & k) << "\n";
    std::cout << "or " << (n | k) << "\n";
    std::cout << "xor " << (n ^ k) << "\n";
    std::cout << "half " << (n >> k) << "\n";
}
