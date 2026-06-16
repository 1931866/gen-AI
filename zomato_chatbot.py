# ============================================================
#  ZOMATO-STYLE RESTAURANT Q&A CHATBOT
#  Task 2 — Python CLI Chatbot
# ============================================================

restaurant_db = {
    "pizza palace":     {"cuisine": "Italian",    "rating": 4.5, "city": "Ahmedabad"},
    "burger barn":      {"cuisine": "American",   "rating": 4.2, "city": "Surat"},
    "biryani bliss":    {"cuisine": "Mughlai",    "rating": 4.7, "city": "Vadodara"},
    "pav bhaji plaza":  {"cuisine": "Indian",     "rating": 4.6, "city": "Mumbai"},
    "sushi sakura":     {"cuisine": "Japanese",   "rating": 4.3, "city": "Bengaluru"},
    "taco town":        {"cuisine": "Mexican",    "rating": 4.1, "city": "Pune"},
    "dal baati delight":{"cuisine": "Rajasthani", "rating": 4.8, "city": "Jaipur"},
    "pasta paradise":   {"cuisine": "Italian",    "rating": 4.4, "city": "Delhi"},
}

def get_restaurant_info(name: str, query_type: str = "cuisine") -> str:
    """Return canned response for a restaurant query."""
    key = name.strip().lower()
    
    if key not in restaurant_db:
        return (f"Sorry, we couldn't find '{name}' in our database. "
                f"Please check the name and try again.")
    
    info = restaurant_db[key]
    display_name = name.title()
    
    responses = {
        "cuisine":  f"Yes, {display_name} serves {info['cuisine']} cuisine. 🍽️",
        "rating":   f"{display_name} has a Zomato rating of ⭐ {info['rating']} / 5.0.",
        "location": f"{display_name} is located in {info['city']}. 📍",
        "all":      (f"🏪 {display_name}\n"
                     f"   Cuisine  : {info['cuisine']}\n"
                     f"   Rating   : ⭐ {info['rating']} / 5.0\n"
                     f"   City     : {info['city']}")
    }
    return responses.get(query_type, responses["all"])


def chatbot():
    """Interactive Zomato-style chatbot loop."""
    print("=" * 55)
    print("  🍴 Welcome to ZomaBot — Your Restaurant Assistant!")
    print("=" * 55)
    print("  Available restaurants:", ", ".join(
        r.title() for r in restaurant_db))
    print("  Query types: cuisine | rating | location | all")
    print("  Type 'exit' to quit.\n")

    while True:
        name = input("Enter restaurant name: ").strip()
        if name.lower() == "exit":
            print("Thanks for using ZomaBot! Goodbye 👋")
            break

        query = input("What do you want to know? (cuisine/rating/location/all): ").strip().lower()
        if query not in ("cuisine", "rating", "location", "all"):
            query = "all"

        print("\n" + get_restaurant_info(name, query) + "\n")
        print("-" * 40)


# ── DEMO (runs when executed directly) ─────────────────────
if __name__ == "__main__":
    print("\n--- DEMO OUTPUT (no input needed) ---\n")
    
    demo_queries = [
        ("Pizza Palace",      "cuisine"),
        ("Biryani Bliss",     "rating"),
        ("Dal Baati Delight", "location"),
        ("Burger Barn",       "all"),
        ("Unknown Cafe",      "cuisine"),
    ]
    
    for restaurant, qtype in demo_queries:
        print(f"Q: What is the {qtype} of '{restaurant}'?")
        print(f"A: {get_restaurant_info(restaurant, qtype)}\n")
    
    print("--- To run interactive mode, call chatbot() ---")
    # chatbot()   # Uncomment to run the interactive loop
