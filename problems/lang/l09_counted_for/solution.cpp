#include <iostream>

int main() {
    int a, b, s;
    std::cin >> a >> b >> s;
    for (int i = a; i <= b; i += s) {
        if (i != a) std::cout << " ";
        std::cout << i;
    }
    std::cout << "\n";
    for (int i = b; i >= a; i -= s) {
        if (i != b) std::cout << " ";
        std::cout << i;
    }
    std::cout << "\n";
}
