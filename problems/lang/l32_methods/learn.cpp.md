**Learn · member functions**

Functions declared inside a `struct` (or `class`) are *methods*: call them with a dot, `b.volume(4)`. A method that does not change the value is marked `const`. Fields are used by name inside the method.

```cpp
struct Box {
    int w, h;
    int volume(int depth) const {
        return w * h * depth;
    }
};

// Box b{2, 3};  b.volume(4) is 24
```
