
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.translate.bleu_score import sentence_bleu, SmoothingFunction
from rouge_score import rouge_scorer
from difflib import SequenceMatcher


# Load a lightweight semantic similarity model
print("Loading semantic similarity model...")

similarity_model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2",
    device="cpu"
)

print("Evaluation model loaded!")


def semantic_similarity(original, paraphrased):
    """Measure how closely both texts preserve meaning."""

    embeddings = similarity_model.encode(
        [original, paraphrased]
    )

    score = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0]

    return float(score)


def calculate_bleu(original, paraphrased):
    """Calculate word-sequence overlap."""

    reference = original.lower().split()
    candidate = paraphrased.lower().split()

    smoothing = SmoothingFunction().method1

    score = sentence_bleu(
        [reference],
        candidate,
        smoothing_function=smoothing
    )

    return score


def calculate_rouge(original, paraphrased):
    """Calculate ROUGE evaluation scores."""

    scorer = rouge_scorer.RougeScorer(
        ["rouge1", "rouge2", "rougeL"],
        use_stemmer=True
    )

    scores = scorer.score(original, paraphrased)

    return {
        metric: {
            "precision": result.precision,
            "recall": result.recall,
            "fmeasure": result.fmeasure
        }
        for metric, result in scores.items()
    }


def textual_difference(original, paraphrased):
    """Measure how much the generated text differs."""

    similarity = SequenceMatcher(
        None,
        original.lower(),
        paraphrased.lower()
    ).ratio()

    difference = 1 - similarity

    return difference


def evaluate_paraphrase(original, paraphrased):
    """Run all evaluation metrics."""

    if not original.strip() or not paraphrased.strip():
        raise ValueError("Both texts must contain valid input.")

    results = {
        "semantic_similarity": semantic_similarity(
            original, paraphrased
        ),
        "bleu": calculate_bleu(original, paraphrased),
        "rouge": calculate_rouge(original, paraphrased),
        "textual_difference": textual_difference(
            original, paraphrased
        )
    }

    return results


def display_evaluation(results):

    print("\nPARAPHRASING EVALUATION REPORT")
    print("=" * 40)

    print(
        f"Semantic Similarity: "
        f"{results['semantic_similarity']:.4f}"
    )

    print(f"BLEU Score: {results['bleu']:.4f}")

    print("\nROUGE Scores:")

    for metric, values in results["rouge"].items():

        print(
            f"{metric}: "
            f"{values['fmeasure']:.4f}"
        )

    print(
        "\nTextual Difference: "
        f"{results['textual_difference']:.4f}"
    )


if __name__ == "__main__":

    original_text = (
        "Artificial intelligence is transforming "
        "the way people work and communicate."
    )

    paraphrased_text = (
        "AI is changing how individuals communicate "
        "and perform their jobs."
    )

    results = evaluate_paraphrase(
        original_text,
        paraphrased_text
    )

    display_evaluation(results)
