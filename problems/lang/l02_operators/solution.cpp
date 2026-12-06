#include <iomanip>
#include <iostream>

int main() {
    int a, b;
    std::cin >> a >> b;
    std::cout << "sum " << a + b << "\n";
    std::cout << "difference " << a - b << "\n";
    std::cout << "product " << a * b << "\n";
    std::cout << "quotient " << a / b << "\n";
    std::cout << "remainder " << a % b << "\n";
    std::cout << "ratio " << std::fixed << std::setprecision(3) << static_cast<double>(a) / b << "\n";
}
