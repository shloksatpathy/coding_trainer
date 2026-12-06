#include <iostream>
#include <string>

enum class Dir { North, East, South, West };

int main() {
    int n, x = 0, y = 0;
    Dir d = Dir::North;
    std::cin >> n;
    for (int i = 0; i < n; i++) {
        std::string cmd;
        std::cin >> cmd;
        if (cmd == "L") {
            d = static_cast<Dir>((static_cast<int>(d) + 3) % 4);
        } else if (cmd == "R") {
            d = static_cast<Dir>((static_cast<int>(d) + 1) % 4);
        } else {
            int k;
            std::cin >> k;
            switch (d) {
                case Dir::North: y += k; break;
                case Dir::East: x += k; break;
                case Dir::South: y -= k; break;
                case Dir::West: x -= k; break;
            }
        }
    }
    std::cout << x << " " << y << " " << "NESW"[static_cast<int>(d)] << "\n";
}
