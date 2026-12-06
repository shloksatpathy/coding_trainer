#include <iostream>
#include <string>
#include <unordered_map>

int main() {
    int n, q;
    std::cin >> n;
    std::unordered_map<std::string, int> m;
    for (int i = 0; i < n; i++) {
        std::string k;
        int v;
        std::cin >> k >> v;
        m[k] = v;
    }
    std::cin >> q;
    for (int i = 0; i < q; i++) {
        std::string k;
        std::cin >> k;
        auto it = m.find(k);
        if (it == m.end()) std::cout << "none\n";
        else std::cout << it->second << "\n";
    }
}
