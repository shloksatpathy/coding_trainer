#include <functional>
#include <iostream>
#include <string>

int main() {
    std::string name;
    int n;
    std::cin >> name >> n;
    std::function<int(int)> op;
    if (name == "double") op = [](int x) { return 2 * x; };
    else if (name == "square") op = [](int x) { return x * x; };
    else op = [](int x) { return -x; };
    for (int i = 0; i < n; i++) {
        int x;
        std::cin >> x;
        std::cout << op(x) << (i < n - 1 ? " " : "\n");
    }
}
