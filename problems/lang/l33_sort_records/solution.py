n = int(input())
people = []
for _ in range(n):
    name, age = input().split()
    people.append((name, int(age)))
people.sort(key=lambda p: (p[1], p[0]))
for name, age in people:
    print(name, age)
