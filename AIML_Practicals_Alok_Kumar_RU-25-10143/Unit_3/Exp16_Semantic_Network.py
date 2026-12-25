# Name : Alok Kumar
# ERP : RU-25-10143
# Semantic Network with Forward Chaining
facts = {("canary", "is_a", "bird"), ("bird", "is_a", "animal"),
         ("bird", "has", "wings"), ("animal", "can", "breathe")}

def forward_chain(facts):
    while True:
        new = set()
        for x, r1, y in facts:
            for a, r2, z in facts:
                # transitivity of is_a and property inheritance
                if r1 == "is_a" and a == y:
                    new.add((x, r2, z))
        if new <= facts:
            return facts
        for f in sorted(new - facts):
            print("Inferred:", *f)
        facts = facts | new

forward_chain(facts)
