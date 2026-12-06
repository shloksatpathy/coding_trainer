#include <iomanip>
#include <iostream>
#include <string>

int main() {
    std::string name;
    int age;
    double height;
    std::cin >> name >> age >> height;
    std::cout << name << " is " << age << " years old and " << std::fixed << std::setprecision(2) << height
              << " m tall\n";
}
