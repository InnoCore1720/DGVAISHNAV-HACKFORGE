def generate_message(name, relationship, amount):
    if relationship == "bestfriend":
        return f"Hey {name} ❤️ whenever you’re free, ₹{amount} is pending. No rush at all."
    
    if relationship == "friend":
        return f"Hi {name}, just a gentle reminder about ₹{amount}. Please settle when comfortable 🙂"
    
    if relationship == "roommate":
        return f"Hey {name}, ₹{amount} is pending for shared expenses. Let’s settle when possible."
    
    if relationship == "family":
        return f"Hi {name}, sharing a reminder about ₹{amount}. Please ignore if already handled."
    
    return f"Reminder: ₹{amount} pending. Please settle when convenient."
