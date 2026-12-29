import re
from collections import Counter


def analyze_text(text):
    words = re.findall(r"\w+(?:['’]\w+)*", text.lower())
    return {
        'characters': len(text),
        'words': len(words),
        'different_words': len(set(words)),
        'most_common': Counter(words).most_common(5),
    }
