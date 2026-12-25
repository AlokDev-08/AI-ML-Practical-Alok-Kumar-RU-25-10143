# Name : Alok Kumar
# ERP : RU-25-10143
# Resolution with Unification in First Order Logic
# Literal = (sign, predicate, args); variables start with '?'
def walk(t, s):
    while t in s:
        t = s[t]
    return t

def unify(a, b):
    s = {}
    for x, y in zip(a, b):
        x, y = walk(x, s), walk(y, s)
        if x == y:
            continue
        if x.startswith("?"):
            s[x] = y
        elif y.startswith("?"):
            s[y] = x
        else:
            return None
    return s

def resolve(c1, c2):
    c2 = [(sg, p, tuple(a + "_2" if a.startswith("?") else a for a in args)) for sg, p, args in c2]
    for l1 in c1:
        for l2 in c2:
            if l1[1] == l2[1] and l1[0] != l2[0]:
                s = unify(l1[2], l2[2])
                if s is None:
                    continue
                rest = [l for l in c1 if l != l1] + [l for l in c2 if l != l2]
                yield frozenset((sg, p, tuple(walk(a, s).replace("_2", "") for a in args))
                                for sg, p, args in rest)

# All men are mortal. Socrates is a man. Prove: Socrates is mortal.
clauses = [
    frozenset({(False, "Man", ("?x",)), (True, "Mortal", ("?x",))}),
    frozenset({(True, "Man", ("Socrates",))}),
    frozenset({(False, "Mortal", ("Socrates",))}),  # negated goal
]

def prove(clauses):
    known = set(clauses)
    while True:
        new = set()
        for a in known:
            for b in known:
                for r in resolve(a, b):
                    if not r:
                        print("Empty clause from:", set(a), "and", set(b))
                        return True
                    new.add(r)
        if new <= known:
            return False
        known |= new

print("Theorem proved" if prove(clauses) else "Cannot prove")
