#include <iostream>
#include <map>
#include <string>
#include <vector>

int main() {
    int n;
    std::cin >> n;
    std::map<int, std::vector<std::string>> g;
    for (int i = 0; i < n; i++) {
        std::string w;
        std::cin >> w;
        g[w.size()].push_back(w);
    }
    for (auto &[len, words] : g) {
        std::cout << len << ":";
        for (auto &w : words) std::cout << " " << w;
        std::cout << "\n";
    }
}
