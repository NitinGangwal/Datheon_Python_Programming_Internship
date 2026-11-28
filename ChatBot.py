import json
import os
import re
import random

# Default FAQ dataset (agar external JSON file na ho toh yeh auto-create ho jayegi)
DEFAULT_FAQ_DATA = {
    "intents": [
        {
            "tag": "greeting",
            "patterns": [r"\bhi\b", r"\bhello\b", r"\bhey\b", r"\bgood morning\b", r"\bgood evening\b", r"\bnamaste\b"],
            "responses": [
                "Hello! Welcome to Datheon Support Assistant. How can I help you today?",
                "Hi there! Ask me about our business hours, services, pricing, or support."
            ]
        },
        {
            "tag": "business_hours",
            "patterns": [r"\bhours\b", r"\btiming\b", r"\bopen\b", r"\bclose\b", r"\bworking days\b", r"\bwhen are you available\b"],
            "responses": [
                "Our standard business hours are Monday to Friday, 9:00 AM to 6:00 PM IST. We are closed on Sundays."
            ]
        },
        {
            "tag": "services_products",
            "patterns": [r"\bproduct", r"\bservice", r"\boffer\b", r"\bwhat do you do\b", r"\binternship\b", r"\bcourse"],
            "responses": [
                "We offer AI automation solutions, software development tools, and hands-on technical internship programs in Python, Web Development, and AI."
            ]
        },
        {
            "tag": "pricing",
            "patterns": [r"\bprice\b", r"\bpricing\b", r"\bcost\b", r"\bfee\b", r"\bcharges\b", r"\bfree\b", r"\bpaid\b"],
            "responses": [
                "Our foundational internship track has zero enrollment fee! For enterprise AI products, custom plans start at $29/month."
            ]
        },
        {
            "tag": "refund_policy",
            "patterns": [r"\brefund\b", r"\breturn\b", r"\bcancel\b", r"\bmoney back\b"],
            "responses": [
                "We offer a 14-day no-questions-asked refund policy on all paid subscriptions. You can cancel anytime from your account settings."
            ]
        },
        {
            "tag": "contact_support",
            "patterns": [r"\bcontact\b", r"\bsupport\b", r"\bemail\b", r"\bphone\b", r"\bhelp\b", r"\bhuman\b", r"\bagent\b"],
            "responses": [
                "You can reach our technical support team via email at support@://example.com or raise a ticket in your workspace portal."
            ]
        },
        {
            "tag": "gratitude",
            "patterns": [r"\bthanks\b", r"\bthank you\b", r"\bthx\b", r"\bappreciate\b"],
            "responses": [
                "You're very welcome! Is there anything else I can assist you with?",
                "Happy to help! Let me know if you have any other questions."
            ]
        }
    ],
    "fallbacks": [
        "I'm sorry, I didn't quite understand that. Could you rephrase? You can ask about: business hours, pricing, services, refunds, or contact support.",
        "Hmm, I don't have information on that yet. Try asking about our timings, products, fees, or support contact."
    ]
}

def load_faq_dataset(filename="faq_dataset.json"):
    """Script ke folder mein JSON dataset load karta hai (ya default file banata hai)."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, filename)

    if not os.path.exists(file_path):
        with open(file_path, "w", encoding="utf-8") as f:
            json.dump(DEFAULT_FAQ_DATA, f, indent=4)

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"⚠️ Error loading JSON dataset ({e}). Using built-in rules.")
        return DEFAULT_FAQ_DATA

def normalize_input(text: str) -> str:
    """User ke input ko lowercase, trim aur extra spaces clean karta hai."""
    text = text.lower().strip()
    text = re.sub(r"[^\w\s?]", "", text)  # Punctuation hatana (question mark chhod kar)
    text = re.sub(r"\s+", " ", text)
    return text

def match_intent(cleaned_text: str, intents: list):
    """Regex patterns ke basis par best matching intent dhoondhta hai."""
    best_intent = None
    highest_matches = 0

    for intent in intents:
        match_count = 0
        for pattern in intent["patterns"]:
            if re.search(pattern, cleaned_text):
                match_count += 1
        if match_count > highest_matches:
            highest_matches = match_count
            best_intent = intent

    return best_intent

def run_chatbot():
    faq_data = load_faq_dataset()
    intents = faq_data.get("intents", [])
    fallbacks = faq_data.get("fallbacks", ["Sorry, I did not understand that."])

    # Conversational State Management
    state = "GREETING"
    exit_commands = {"bye", "exit", "quit", "goodbye", "stop"}

    print("==========================================================")
    print("       DATHEON RULE-BASED TERMINAL ASSISTANT              ")
    print("==========================================================")
    print("Bot: Hello! I am your virtual assistant.")
    print("Bot: Ask me about hours, services, pricing, refunds, or support.")
    print("Bot: Type 'bye', 'exit', or 'quit' anytime to end the chat.\n")

    state = "ACTIVE_QUERY"

    while state != "EXIT":
        try:
            user_raw = input("You: ")
        except (KeyboardInterrupt, EOFError):
            print("\nBot: Session interrupted. Goodbye!")
            break

        cleaned = normalize_input(user_raw)

        if not cleaned:
            print("Bot: Please type a message so I can help you.\n")
            continue

        # Clean exit check
        if cleaned in exit_commands or any(re.search(rf"\b{cmd}\b", cleaned) for cmd in exit_commands):
            state = "EXIT"
            print("Bot: Thank you for chatting with us! Have a great day. Goodbye! 👋")
            break

        # Intent identification
        matched_intent = match_intent(cleaned, intents)

        if matched_intent:
            state = "RESOLUTION"
            response = random.choice(matched_intent["responses"])
            print(f"Bot: {response}\n")
            state = "ACTIVE_QUERY"
        else:
            fallback_msg = random.choice(fallbacks)
            print(f"Bot: {fallback_msg}\n")

if __name__ == "__main__":
    run_chatbot()


