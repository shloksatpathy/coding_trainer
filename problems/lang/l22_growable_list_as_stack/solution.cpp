#include <iostream>
#include <string>
#include <vector>

int main() {
    int q;
    std::cin >> q;
    std::vector<int> v;
    for (int i = 0; i < q; i++) {
        std::string cmd;
        std::cin >> cmd;
        if (cmd == "push") {
            int x;
            std::cin >> x;
            v.push_back(x);
        } else if (v.empty()) {
            std::cout << "empty\n";
        } else {
            std::cout << v.back() << "\n";
            if (cmd == "pop") v.pop_back();
        }
    }
}
