# AI-Powered Paraphrasing Tool

An NLP-based application that uses a Transformer model to rewrite text while attempting to preserve its original meaning. It also provides grammar checking, repetition detection, and automatic evaluation metrics.

## Features

- **AI Paraphrasing:** Uses Google's FLAN-T5-small model through Hugging Face Transformers.
- **Text Preprocessing:** Cleans and normalizes user input.
- **Grammar and Spelling Checking:** Uses LanguageTool.
- **Repetition Detection:** Identifies repeated words in generated text.
- **Semantic Similarity:** Uses Sentence Transformers to compare original and paraphrased text.
- **Text Evaluation:** Calculates BLEU, ROUGE, and textual difference.
- **Result Storage:** Saves evaluation results in CSV format.
- **Performance Visualization:** Generates graphs using Matplotlib.

## Technologies Used

- Python
- Hugging Face Transformers
- FLAN-T5-small
- PyTorch
- Sentence Transformers
- spaCy
- LanguageTool
- NLTK
- Scikit-learn
- Pandas
- Matplotlib

## Project Structure

```text
AI_Paraphrasing_tool/
├── src/
│   ├── preprocessing.py
│   ├── paraphraser.py
│   ├── grammar_checker.py
│   ├── evaluator.py
│   ├── quality_checker.py
│   └── visualizer.py
├── tests/
├── results/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

1. Clone the repository:

```bash
git clone https://github.com/repos
cd AI_Paraphrasing_tool
```

2. Create a virtual environment:

```bash
python -m venv .venv
```

3. Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Run the application:

```bash
python main.py
```

The application uses Java through LanguageTool for grammar checking. Install a compatible Java runtime if it is not already available.

## Usage

1. Start the application.
2. Enter a paragraph.
3. Type `END` on a new line.
4. View the generated paraphrase.
5. Review grammar and repetition reports.
6. Review the evaluation metrics.
7. Find saved results in the `results/` directory.

## Evaluation Metrics

| Metric | Purpose |
|---|---|
| Semantic Similarity | Estimates meaning similarity |
| BLEU | Measures n-gram overlap |
| ROUGE | Measures word and phrase overlap |
| Textual Difference | Estimates surface-level wording difference |
| Repetition Ratio | Measures repeated word frequency |

These metrics are indicators, not definitive proof of paraphrase quality. Human review is also necessary.

## Results

The `results/` directory contains evaluation data and generated performance graphs.

- Semantic similarity graph
- BLEU and ROUGE comparison graph
- Textual difference graph
- Evaluation CSV report

## Limitations

- FLAN-T5-small may occasionally omit information or repeat words.
- Semantic similarity does not guarantee factual accuracy.
- BLEU and ROUGE depend on lexical overlap.
- Textual difference is not a plagiarism detector.
- Generated output should be reviewed before use.

## Future Improvements

- Add a graphical web interface.
- Improve paraphrasing quality using a dedicated paraphrasing model.
- Add readability and fluency evaluation.
- Add support for multiple languages.
- Develop a downloadable evaluation report.

## Author

Developed as an NLP and Transformer-based academic project.
