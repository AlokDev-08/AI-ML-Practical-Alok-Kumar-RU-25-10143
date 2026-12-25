# Name : Alok Kumar
# ERP : RU-25-10143
# University Course Advisory System
courses = {
    "Machine Learning": {"ai", "maths", "python"},
    "Cyber Security": {"networks", "security"},
    "Web Development": {"web", "design", "javascript"},
    "Data Analytics": {"data", "maths", "python"},
}

def recommend(interests):
    scores = {c: len(tags & interests) for c, tags in courses.items()}
    return sorted([(c, s) for c, s in scores.items() if s], key=lambda x: -x[1])

text = input("Enter interests (comma separated, e.g. ai,python): ")
result = recommend({w.strip().lower() for w in text.split(",")})
if result:
    for course, score in result:
        print(f"{course} (matches: {score})")
else:
    print("No matching elective found.")
