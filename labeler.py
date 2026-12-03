# Dataset Labeling Tool
# For annotating AI training data

def label_sentiment(text):
    positive = ["good", "great", "love", "amazing", "excellent", "happy"]
    negative = ["bad", "terrible", "hate", "awful", "worst", "sad"]
    
    text_lower = text.lower()
    pos_count = sum(1 for w in positive if w in text_lower)
    neg_count = sum(1 for w in negative if w in text_lower)
    
    if pos_count > neg_count:
        return "POSITIVE"
    elif neg_count > pos_count:
        return "NEGATIVE"
    else:
        return "NEUTRAL"

def check_toxicity(text):
    toxic_words = ["stupid", "idiot", "hate you", "kill", "dumb"]
    text_lower = text.lower()
    for word in toxic_words:
        if word in text_lower:
            return "TOXIC"
    return "CLEAN"

def quality_score(text):
    # Simple quality check: length + punctuation
    score = 0
    if len(text) > 20:
        score += 50
    if text[0].isupper():
        score += 25
    if text.endswith((".", "!", "?")):
        score += 25
    return f"{score}/100"

# Test data - like real annotation work
samples = [
    "I love this product, it's amazing!",
    "This is terrible, worst experience ever",
    "The weather is okay today",
    "You are stupid and dumb",
    "AI is transforming how we work",
]

for s in samples:
    print(f"Text: {s}")
    print(f" Sentiment: {label_sentiment(s)}")
    print(f" Toxicity: {check_toxicity(s)}")
    print(f" Quality: {quality_score(s)}")
    print("-" * 40)
