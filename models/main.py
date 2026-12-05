
import csv
import os
from datetime import datetime

from src.preprocessing import clean_text
from src.paraphraser import load_model, paraphrase_text
from src.grammar_checker import check_grammar, display_report
from src.evaluator import evaluate_paraphrase, display_evaluation
from src.quality_checker import check_repetition


# Results folder and CSV file
RESULTS_DIR = "results"
CSV_FILE = os.path.join(RESULTS_DIR, "evaluation_report.csv")


# Save evaluation results to CSV
def save_results(original, paraphrased, metrics):

    os.makedirs(RESULTS_DIR, exist_ok=True)

    file_exists = os.path.exists(CSV_FILE)

    with open(CSV_FILE, "a", newline="", encoding="utf-8") as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "Date",
                "Original Text",
                "Paraphrased Text",
                "Semantic Similarity",
                "BLEU",
                "ROUGE-1",
                "ROUGE-2",
                "ROUGE-L",
                "Textual Difference"
            ])

        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            original,
            paraphrased,
            metrics["semantic_similarity"],
            metrics["bleu"],
            metrics["rouge"]["rouge1"]["fmeasure"],
            metrics["rouge"]["rouge2"]["fmeasure"],
            metrics["rouge"]["rougeL"]["fmeasure"],
            metrics["textual_difference"]
        ])

    print("\nResults saved to:", CSV_FILE)


# Get paragraph from user
def get_user_input():

    print("\nEnter your paragraph.")
    print("Type END on a new line when finished:\n")

    lines = []

    while True:

        line = input()

        if line.strip().upper() == "END":
            break

        lines.append(line)

    return "\n".join(lines)


# Main application
def main():

    print("=" * 55)
    print("       AI-POWERED PARAPHRASING TOOL")
    print("=" * 55)

    print("\nLoading AI models...")

    tokenizer, model = load_model()

    print("\nApplication ready!")

    while True:

        original_text = get_user_input()

        if not original_text.strip():
            print("Please enter some text.")
            continue

        try:

            # Step 1: Preprocessing
            cleaned_text = clean_text(original_text)

            # Step 2: Generate paraphrase
            print("\nGenerating paraphrase...")

            paraphrased = paraphrase_text(
                cleaned_text,
                tokenizer,
                model
            )

            # Step 3: Display original text
            print("\n" + "=" * 55)
            print("ORIGINAL TEXT")
            print("=" * 55)
            print(cleaned_text)

            # Step 4: Display paraphrased text
            print("\n" + "=" * 55)
            print("PARAPHRASED TEXT")
            print("=" * 55)
            print(paraphrased)

            # Step 5: Grammar and spelling check
            print("\nChecking grammar and spelling...")

            issues = check_grammar(paraphrased)

            display_report(paraphrased, issues)

            # Step 6: Repetition check
            print("\nChecking repetition...")

            repetition = check_repetition(paraphrased)

            print("Repeated words:", repetition["repeated_words"])

            print(
                "Repetition ratio:",
                round(repetition["repetition_ratio"], 4)
            )

            # Step 7: Evaluate paraphrasing quality
            print("\nEvaluating paraphrasing quality...")

            metrics = evaluate_paraphrase(
                cleaned_text,
                paraphrased
            )

            display_evaluation(metrics)

            # Step 8: Save results
            save_results(
                cleaned_text,
                paraphrased,
                metrics
            )

        except Exception as error:

            print("\nAn error occurred:", error)

        # Ask user whether to continue
        choice = input(
            "\nParaphrase another paragraph? (y/n): "
        ).strip().lower()

        if choice != "y":
            break

    print("\nThank you for using the AI Paraphrasing Tool!")


if __name__ == "__main__":
    main()


