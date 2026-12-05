
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.evaluator import evaluate_paraphrase


test_cases = [
    {
        "name": "Good paraphrase",
        "original": "Technology helps people communicate quickly.",
        "paraphrased": "Technology allows people to communicate faster."
    },
    {
        "name": "Unrelated output",
        "original": "Technology helps people communicate quickly.",
        "paraphrased": "The weather is sunny today."
    },
    {
        "name": "Repeated words",
        "original": "Education helps students gain knowledge.",
        "paraphrased": "Education helps students learn knowledge and gain knowledge."
    }
]

print("\nPARAPHRASING QUALITY TESTS")
print("=" * 55)

for case in test_cases:
    metrics = evaluate_paraphrase(
        case["original"],
        case["paraphrased"]
    )

    print(f"\nTest: {case['name']}")
    print(f"Semantic Similarity: {metrics['semantic_similarity']:.4f}")
    print(f"BLEU: {metrics['bleu']:.4f}")
    print(f"ROUGE-L: {metrics['rouge']['rougeL']['fmeasure']:.4f}")
    print(f"Textual Difference: {metrics['textual_difference']:.4f}")
