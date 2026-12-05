
import os
import pandas as pd
import matplotlib.pyplot as plt

# File locations
CSV_FILE = "results/evaluation_report.csv"
RESULTS_DIR = "results"


def generate_graphs():

    # Check whether CSV exists
    if not os.path.exists(CSV_FILE):
        print("Evaluation CSV file not found!")
        return

    # Load evaluation results
    df = pd.read_csv(CSV_FILE)

    if df.empty:
        print("No evaluation results available!")
        return

    os.makedirs(RESULTS_DIR, exist_ok=True)

    # 1. Semantic Similarity Graph
    plt.figure(figsize=(8, 5))
    plt.plot(
        range(1, len(df) + 1),
        df["Semantic Similarity"],
        marker="o"
    )
    plt.title("Semantic Similarity Across Tests")
    plt.xlabel("Test Number")
    plt.ylabel("Semantic Similarity")
    plt.grid(True)
    plt.savefig(
        os.path.join(RESULTS_DIR, "semantic_similarity.png")
    )
    plt.close()

    # 2. BLEU and ROUGE Comparison
    plt.figure(figsize=(9, 5))

    metrics = ["BLEU", "ROUGE-1", "ROUGE-2", "ROUGE-L"]

    averages = [
        df[metric].mean()
        for metric in metrics
    ]

    plt.bar(metrics, averages)
    plt.title("Average BLEU and ROUGE Scores")
    plt.xlabel("Evaluation Metrics")
    plt.ylabel("Average Score")
    plt.savefig(
        os.path.join(RESULTS_DIR, "overlap_metrics.png")
    )
    plt.close()

    # 3. Textual Difference Graph
    plt.figure(figsize=(8, 5))
    plt.bar(
        range(1, len(df) + 1),
        df["Textual Difference"]
    )
    plt.title("Textual Difference Across Tests")
    plt.xlabel("Test Number")
    plt.ylabel("Textual Difference")
    plt.savefig(
        os.path.join(RESULTS_DIR, "textual_difference.png")
    )
    plt.close()

    print("\nPerformance graphs generated successfully!")

    print("\nSaved graphs:")
    print("1. results/semantic_similarity.png")
    print("2. results/overlap_metrics.png")
    print("3. results/textual_difference.png")


if __name__ == "__main__":
    generate_graphs()
