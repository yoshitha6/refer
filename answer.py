def compare_options(option1, option2, criteria):
    print("\n⚖️  Comparison Result\n")

    for key in criteria:
        print(f"🔹 {key}")
        print(f"  {option1}: {criteria[key][option1]}")
        print(f"  {option2}: {criteria[key][option2]}")
        print("-" * 40)

def recommend(priority, option1, option2, criteria):
    print("\n🧠 Recommendation\n")

    if priority in criteria:
        score1 = criteria[priority][option1]
        score2 = criteria[priority][option2]

        if score1 > score2:
            print(f"✅ Choose {option1} because it performs better in {priority}.")
        elif score2 > score1:
            print(f"✅ Choose {option2} because it performs better in {priority}.")
        else:
            print("🤝 Both options are equally good for your priority.")
    else:
        print("⚠️ Priority not found. Please choose a valid criterion.")

# -------- MAIN PROGRAM -------- #

option1 = "MERN Stack"
option2 = "Django + React"

criteria = {
    "Ease of Learning": {
        option1: 8,
        option2: 6
    },
    "Scalability": {
        option1: 7,
        option2: 9
    },
    "Development Speed": {
        option1: 9,
        option2: 7
    },
    "Community Support": {
        option1: 9,
        option2: 8
    }
}

print("🎯 Welcome to The Referee Tool")
print(f"Comparing: {option1} vs {option2}")

compare_options(option1, option2, criteria)

print("\nWhat is most important to you?")
print("Options:", ", ".join(criteria.keys()))

priority = input("Enter your priority: ")

recommend(priority, option1, option2, criteria)
