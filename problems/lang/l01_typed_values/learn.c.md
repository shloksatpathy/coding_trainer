**Learn · variables, input and printf**

Every variable has a type: `int` (whole), `double` (decimal), `char name[64]` (text). `scanf` reads values and needs `&` in front of numbers; `printf` prints with placeholders: `%d` int, `%f` double (`%.1f` = 1 decimal), `%s` text.

```c
char city[64];
int year;
double rate;
scanf("%63s %d %lf", city, &year, &rate);
printf("%s in %d: %.1f%%\n", city, year, rate);
```

With the input `Oslo 2024 3.26` this prints `Oslo in 2024: 3.3%`.
