#include <iomanip>
#include <iostream>

struct Point {
    int x;
    int y;
};

int main() {
    Point a, b;
    std::cin >> a.x >> a.y >> b.x >> b.y;
    int dx = a.x - b.x, dy = a.y - b.y;
    std::cout << "dist2 " << dx * dx + dy * dy << "\n";
    std::cout << std::fixed << std::setprecision(1) << "mid " << (a.x + b.x) / 2.0 << " " << (a.y + b.y) / 2.0 << "\n";
}
