#include <iostream>
#include <map>
#include <string>

int main() {
    int n;
    std::cin >> n;
    std::map<std::string, int> m;
    for (int i = 0; i < n; i++) {
        std::string w;
        std::cin >> w;
        m[w]++;
    }
    for (auto &[word, count] : m) {
        std::cout << word << " " << count << "\n";
    }
}
