import math
from collections import Counter

def analyze_text(text):
    words = text.lower().split()

    if len(words) < 10:
        return "Text too short to analyze ⚠️", 0

    word_counts = Counter(words)
    total_words = len(words)

    entropy = 0
    for count in word_counts.values():
        p = count / total_words
        entropy -= p * math.log2(p)

    perplexity = 2 ** entropy

    if perplexity < 20:
        return "Likely AI-Generated 🤖", round(85 - perplexity, 2)
    elif perplexity < 40:
        return "Possibly AI-Generated ⚠️", round(60 - (perplexity / 2), 2)
    else:
        return "Likely Human-Written ✍️", round(min(perplexity, 95), 2)
