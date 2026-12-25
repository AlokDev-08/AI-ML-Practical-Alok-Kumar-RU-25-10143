# Name : Alok Kumar
# ERP : RU-25-10143
# Legal Eligibility Checker (simplified rules for India)
def check(age, has_licence_test):
    return {
        "Voting": age >= 18,
        "Driving (car)": age >= 18 and has_licence_test,
        "Adult employment": age >= 18,
    }

age = int(input("Enter age: "))
test = input("Passed driving test? (y/n): ").lower() == "y"
for name, ok in check(age, test).items():
    print(f"{name}: {'Eligible' if ok else 'Not eligible'}")
