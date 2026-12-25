# Name : Alok Kumar
# ERP : RU-25-10143
# Alpha-Beta Pruning compared with plain Min-Max
tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]]]
count = 0

def minmax(node, is_max):
    global count
    if isinstance(node, int):
        count += 1
        return node
    values = [minmax(c, not is_max) for c in node]
    return max(values) if is_max else min(values)

def alphabeta(node, is_max, a=float("-inf"), b=float("inf")):
    global count
    if isinstance(node, int):
        count += 1
        return node
    best = float("-inf") if is_max else float("inf")
    for child in node:
        v = alphabeta(child, not is_max, a, b)
        if is_max:
            best = max(best, v); a = max(a, best)
        else:
            best = min(best, v); b = min(b, best)
        if a >= b:
            break
    return best

for name, fn in [("Min-Max", minmax), ("Alpha-Beta", alphabeta)]:
    count = 0
    value = fn(tree, True)
    print(f"{name}: value={value}, leaves evaluated={count}")
