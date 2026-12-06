**Learn · switch**

`switch` compares one integer against `case` labels. Each case must end with `break`, or execution falls through into the next case. `default` catches everything else.

```c
switch (n) {
    case 1:
        printf("one\n");
        break;
    case 2:
    case 3:
        printf("two or three\n");
        break;
    default:
        printf("other\n");
}
```
