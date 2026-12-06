n = int(input())
stock = {}
for _ in range(n):
    cmd, name, qty = input().split()
    qty = int(qty)
    if cmd == "add":
        stock[name] = stock.get(name, 0) + qty
    elif stock.get(name, 0) < qty:
        print("error: not enough", name)
    else:
        stock[name] -= qty
for name in sorted(stock):
    if stock[name] > 0:
        print(name, stock[name])
print("total", sum(stock.values()))
