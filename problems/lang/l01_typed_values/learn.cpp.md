**Learn · variables, input and cout**

Every variable has a type: `int` (whole), `double` (decimal), `std::string` (text). `std::cin >>` reads one value of the variable's type; `std::cout <<` prints. `std::fixed << std::setprecision(1)` (from `<iomanip>`) fixes the number of decimals.

```cpp
std::string city;
int year;
double rate;
std::cin >> city >> year >> rate;
std::cout << city << " in " << year << ": " << std::fixed << std::setprecision(1) << rate << "%\n";
```

With the input `Oslo 2024 3.26` this prints `Oslo in 2024: 3.3%`.
