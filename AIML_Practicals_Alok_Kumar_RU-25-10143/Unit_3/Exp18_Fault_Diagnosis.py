# Name : Alok Kumar
# ERP : RU-25-10143
# Rule-based Expert System: car fault diagnosis
rules = [
    ({"no_start", "no_lights"}, "Battery is dead"),
    ({"no_start", "lights_ok"}, "Starter motor or fuel problem"),
    ({"overheating", "low_coolant"}, "Coolant leak"),
    ({"squealing_noise", "braking"}, "Brake pads are worn"),
]
symptoms = sorted({s for cond, _ in rules for s in cond})
print("Symptoms:", ", ".join(symptoms))
given = {s.strip() for s in input("Enter symptoms (comma separated): ").split(",")}

found = [fault for cond, fault in rules if cond <= given]
print("Diagnosis:", "; ".join(found) if found else "Unknown fault, consult a mechanic")
