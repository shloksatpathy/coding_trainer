#include <iostream>

void divmod(int a, int b, int &q, int &r) {
    q = a / b;
    r = a % b;
}

int main() {
    int a, b, q, r;
    std::cin >> a >> b;
    divmod(a, b, q, r);
    std::cout << q << " " << r << "\n";
}
