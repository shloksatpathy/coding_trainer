#include <iostream>
#include <map>
#include <string>

int main() {
    int n;
    std::cin >> n;
    std::map<std::string, int> stock;
    for (int i = 0; i < n; i++) {
        std::string cmd, name;
        int qty;
        std::cin >> cmd >> name >> qty;
        if (cmd == "add") {
            stock[name] += qty;
        } else if (stock[name] < qty) {
            std::cout << "error: not enough " << name << "\n";
        } else {
            stock[name] -= qty;
        }
    }
    int total = 0;
    for (auto &[name, qty] : stock) {
        total += qty;
        if (qty > 0) std::cout << name << " " << qty << "\n";
    }
    std::cout << "total " << total << "\n";
}
