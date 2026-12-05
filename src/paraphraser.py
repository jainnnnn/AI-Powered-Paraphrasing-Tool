
import torch
from transformers import AutoTokenizer, AutoModelForSeq2SeqLM


# Model configuration
MODEL_NAME = "google/flan-t5-small"

# We are using CPU
DEVICE = torch.device("cpu")


def load_model():
    """Load the pretrained FLAN-T5 model and tokenizer."""

    print("Loading tokenizer...")

    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    print("Loading transformer model...")

    model = AutoModelForSeq2SeqLM.from_pretrained(MODEL_NAME)

    model.to(DEVICE)
    model.eval()

    print("Model loaded successfully!")

    return tokenizer, model


def paraphrase_text(text, tokenizer, model):
    """Generate a paraphrased version of input text."""

    # Give the model an instruction
    prompt = (
        "Paraphrase the following text while preserving "
        "its original meaning and improving clarity: "
        + text
    )

    # Convert text into tokens
    inputs = tokenizer(
        prompt,
        return_tensors="pt",
        max_length=512,
        truncation=True
    )

    # Generate paraphrased text
    with torch.no_grad():

        outputs = model.generate(
            inputs["input_ids"].to(DEVICE),
            attention_mask=inputs["attention_mask"].to(DEVICE),
            max_new_tokens=128,
            num_beams=2,
            do_sample=False,
            repetition_penalty=1.2,
            no_repeat_ngram_size=3
        )

    # Convert generated tokens back into text
    paraphrased_text = tokenizer.decode(
        outputs[0],
        skip_special_tokens=True
    )

    return paraphrased_text


# Test the paraphrasing model
if __name__ == "__main__":

    tokenizer, model = load_model()

    sample_text = (
        "Artificial intelligence is transforming "
        "the way people work and communicate."
    )

    print("\nORIGINAL TEXT:")
    print(sample_text)

    result = paraphrase_text(
        sample_text,
        tokenizer,
        model
    )

    print("\nPARAPHRASED TEXT:")
    print(result)
