#include <iostream>
#include <set>

int main() {
    int n, x;
    std::cin >> n;
    std::set<int> s;
    for (int i = 0; i < n; i++) {
        std::cin >> x;
        if (!s.insert(x).second) {
            std::cout << x << "\n";
            return 0;
        }
    }
    std::cout << "none\n";
}
