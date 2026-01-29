def detect_phishing(text):
    keywords = ["urgent", "verify", "password", "click here", "bank"]
    for k in keywords:
        if k in text.lower():
            return "PHISHING"
    return "LEGIT"
