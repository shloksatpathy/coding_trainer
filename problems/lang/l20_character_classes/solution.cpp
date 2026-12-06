#include <cctype>
#include <iostream>
#include <string>

int main() {
    std::string s;
    std::getline(std::cin, s);
    int letters = 0, digits = 0, spaces = 0, other = 0;
    for (char &c : s) {
        if (std::isalpha(c)) letters++;
        else if (std::isdigit(c)) digits++;
        else if (c == ' ') spaces++;
        else other++;
        c = static_cast<char>(std::toupper(c));
    }
    std::cout << "letters " << letters << " digits " << digits << " spaces " << spaces << " other " << other << "\n";
    std::cout << s << "\n";
}
