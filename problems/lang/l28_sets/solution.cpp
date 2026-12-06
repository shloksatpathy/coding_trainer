#include <iostream>
#include <set>

int main() {
    int n, m, x;
    std::set<int> a, b;
    std::cin >> n;
    for (int i = 0; i < n; i++) {
        std::cin >> x;
        a.insert(x);
    }
    std::cin >> m;
    for (int i = 0; i < m; i++) {
        std::cin >> x;
        b.insert(x);
    }
    int both = 0;
    for (int v : a) both += b.count(v);
    std::cout << "a " << a.size() << "\n";
    std::cout << "both " << both << "\n";
    std::cout << "either " << a.size() + b.size() - both << "\n";
}
