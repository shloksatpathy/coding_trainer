#include <iostream>
#include <string>

int main() {
    std::string w;
    std::cin >> w;
    std::cout << "first " << w[0] << "\n";
    std::cout << "last " << w.back() << "\n";
    std::cout << "middle " << w.substr(1, w.size() - 2) << "\n";
    std::cout << "length " << w.size() << "\n";
}
