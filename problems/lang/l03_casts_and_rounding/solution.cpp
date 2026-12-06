#include <cmath>
#include <iomanip>
#include <iostream>

int main() {
    double x;
    std::cin >> x;
    std::cout << "truncated " << static_cast<long long>(x) << "\n";
    std::cout << "rounded " << std::llround(x) << "\n";
    std::cout << "floor " << static_cast<long long>(std::floor(x)) << "\n";
    std::cout << "ceil " << static_cast<long long>(std::ceil(x)) << "\n";
    std::cout << "squared " << std::fixed << std::setprecision(2) << x * x << "\n";
}
