
import re
import spacy

# Initialize lightweight English NLP pipeline
nlp = spacy.blank("en")

# Add sentence segmentation
nlp.add_pipe("sentencizer")


def validate_input(text):
    """Check whether the input text is valid."""

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    if not text.strip():
        raise ValueError("Input text cannot be empty.")

    return True


def clean_text(text):
    """Clean unnecessary spaces and unwanted characters."""

    validate_input(text)

    # Remove control characters except normal whitespace
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", text)

    # Normalize multiple spaces and newlines
    text = re.sub(r"\s+", " ", text)

    return text.strip()


def tokenize_text(text):
    """Split text into individual tokens."""

    cleaned_text = clean_text(text)

    doc = nlp(cleaned_text)

    tokens = [token.text for token in doc]

    return tokens


def split_sentences(text):
    """Split a paragraph into individual sentences."""

    cleaned_text = clean_text(text)

    doc = nlp(cleaned_text)

    sentences = [sent.text for sent in doc.sents]

    return sentences


# Test the preprocessing module
if __name__ == "__main__":

    sample_text = """
    Artificial Intelligence is changing the WORLD!!!
    It helps people automate their daily tasks.
    """

    print("ORIGINAL TEXT:")
    print(sample_text)

    cleaned = clean_text(sample_text)

    print("\nCLEANED TEXT:")
    print(cleaned)

    print("\nTOKENS:")
    print(tokenize_text(cleaned))

    print("\nSENTENCES:")
    print(split_sentences(cleaned))
