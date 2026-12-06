#include <exception>
#include <iostream>
#include <stdexcept>
#include <string>

int main() {
    int n;
    std::cin >> n;
    long long sum = 0;
    int invalid = 0;
    for (int i = 0; i < n; i++) {
        std::string word;
        std::cin >> word;
        try {
            size_t used;
            long long v = std::stoll(word, &used);
            if (used != word.size()) throw std::invalid_argument("leftovers");
            sum += v;
        } catch (const std::exception &) {
            invalid++;
        }
    }
    std::cout << "sum " << sum << " invalid " << invalid << "\n";
}
