#include <iostream>

int fib(int n) {
    if (n < 2) return n;
    return fib(n - 1) + fib(n - 2);
}

int digit_sum(int m) {
    if (m == 0) return 0;
    return m % 10 + digit_sum(m / 10);
}

int main() {
    int n, m;
    std::cin >> n >> m;
    std::cout << "fib " << fib(n) << "\n";
    std::cout << "digits " << digit_sum(m) << "\n";
}
