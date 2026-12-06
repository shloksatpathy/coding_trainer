#include <iostream>
#include <sstream>
#include <string>
#include <vector>

int main() {
    std::string line, w;
    std::getline(std::cin, line);
    std::istringstream in(line);
    std::vector<std::string> words;
    while (in >> w) words.push_back(w);
    std::cout << words.size() << "\n";
    for (int i = words.size() - 1; i >= 0; i--) {
        std::cout << words[i] << (i > 0 ? " " : "\n");
    }
}
