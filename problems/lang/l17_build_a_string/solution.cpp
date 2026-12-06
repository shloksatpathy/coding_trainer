#include <algorithm>
#include <iostream>
#include <string>

int main() {
    std::string w;
    int n;
    std::cin >> w >> n;
    std::string out;
    for (int i = 0; i < n; i++) {
        if (i > 0) out += "-";
        out += w;
    }
    std::cout << out << "\n";
    std::reverse(w.begin(), w.end());
    std::cout << w << "\n";
}
