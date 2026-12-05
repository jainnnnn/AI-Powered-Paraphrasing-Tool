
import re
from collections import Counter


def check_repetition(text):
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())

    if not words:
        return {
            "repeated_words": [],
            "repetition_ratio": 0.0
        }

    counts = Counter(words)

    repeated = [
        word for word, count in counts.items()
        if count > 1
    ]

    repetition_ratio = (
        sum(count - 1 for count in counts.values()) / len(words)
    )

    return {
        "repeated_words": repeated,
        "repetition_ratio": repetition_ratio
    }


if __name__ == "__main__":
    sample = "Technology makes communication easier and easier."

    result = check_repetition(sample)

    print("Repeated words:", result["repeated_words"])
    print("Repetition ratio:", round(result["repetition_ratio"], 4))
