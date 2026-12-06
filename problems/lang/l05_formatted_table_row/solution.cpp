#include <iomanip>
#include <iostream>
#include <string>

int main() {
    std::string name;
    int n;
    double x;
    std::cin >> name >> n >> x;
    std::cout << std::left << std::setw(8) << name << "|" << std::right << std::setw(5) << n << "|" << std::fixed
              << std::setprecision(3) << std::setw(9) << x << "|\n";
}
