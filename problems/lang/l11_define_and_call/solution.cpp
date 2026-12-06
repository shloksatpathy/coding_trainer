#include <iostream>
#include <string>

int clamp(int x, int lo, int hi) {
    if (x < lo) return lo;
    if (x > hi) return hi;
    return x;
}

void show(const std::string &label, int value) {
    std::cout << label << ": " << value << "\n";
}

int main() {
    int x, lo, hi;
    std::cin >> x >> lo >> hi;
    show("input", x);
    show("clamped", clamp(x, lo, hi));
}
