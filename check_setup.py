import torch
import transformers
import nltk
import spacy
import pandas
import matplotlib

print("Environment Verification")
print("------------------------")

print("PyTorch:", torch.__version__)
print("Transformers:", transformers.__version__)
print("NLTK:", nltk.__version__)
print("spaCy:", spacy.__version__)
print("Pandas:", pandas.__version__)
print("Matplotlib:", matplotlib.__version__)

print("CUDA Available:", torch.cuda.is_available())

print("\nSetup completed successfully!")