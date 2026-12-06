**Learn · switch**

`switch` compares one integer against `case` labels. Each case must end with `break`, or execution falls through into the next case. `default` catches everything else.

```cpp
switch (n) {
    case 1:
        std::cout << "one\n";
        break;
    case 2:
    case 3:
        std::cout << "two or three\n";
        break;
    default:
        std::cout << "other\n";
}
```
