import os

# These must be set before importing Hugging Face libraries.
os.environ["HF_HUB_DISABLE_XET"] = "1"
os.environ["HF_HOME"] = os.path.abspath("./.hf-cache-http")

import truststore

# Use certificates trusted by macOS.
truststore.inject_into_ssl()

from huggingface_hub import snapshot_download
from sentence_transformers import SentenceTransformer

model_directory = snapshot_download(
    repo_id="sentence-transformers/all-MiniLM-L6-v2",
    local_dir="./models/all-MiniLM-L6-v2-fresh",
    force_download=True,
    allow_patterns=[
        "*.json",
        "*.txt",
        "*.safetensors",
        "1_Pooling/*",
    ],
)

print("Downloaded to:", model_directory)

model = SentenceTransformer(
    model_directory,
    device="mps",
    local_files_only=True,
)

embeddings = model.encode(
    ["This is a test sentence."],
    normalize_embeddings=True,
)

print(embeddings.shape)
# (1, 384)
