#include <iostream>
#include <string>

int main() {
    std::string s;
    std::getline(std::cin, s);
    char a, b;
    std::cin >> a >> b;
    int count = 0;
    for (char &c : s) {
        if (c == a) {
            c = b;
            count++;
        }
    }
    std::cout << s << "\n";
    std::cout << "count " << count << "\n";
}
