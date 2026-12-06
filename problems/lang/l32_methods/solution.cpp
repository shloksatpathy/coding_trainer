#include <iostream>

struct Rect {
    int w, h;
    int area() const { return w * h; }
    int perimeter() const { return 2 * (w + h); }
    bool is_square() const { return w == h; }
};

int main() {
    Rect r;
    std::cin >> r.w >> r.h;
    std::cout << "area " << r.area() << "\n";
    std::cout << "perimeter " << r.perimeter() << "\n";
    std::cout << "square " << (r.is_square() ? "yes" : "no") << "\n";
}
