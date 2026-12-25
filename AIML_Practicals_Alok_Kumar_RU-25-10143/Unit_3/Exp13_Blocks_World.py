# Name : Alok Kumar
# ERP : RU-25-10143
# Blocks World: on, clear, on_table
on = {("A", "B"), ("B", "C")}
on_table = {"C", "D"}
blocks = {"A", "B", "C", "D"}

def clear(x):
    return all(below != x for _, below in on)

def can_stack(x, y):
    return x != y and clear(x) and clear(y)

def stack(x, y):
    if not can_stack(x, y):
        print(f"Invalid: cannot stack {x} on {y}")
        return
    for pair in list(on):
        if pair[0] == x:
            on.remove(pair)
    on_table.discard(x)
    on.add((x, y))
    print(f"Stacked {x} on {y}")

for b in sorted(blocks):
    print(b, "clear:", clear(b), "| on table:", b in on_table)
stack("D", "B")
stack("D", "A")
print("on:", sorted(on))
