
# TinyGPT Learning Project

A small GPT-style Transformer built with PyTorch for learning.

## What this project teaches

- character tokenization
- token embeddings
- positional embeddings
- causal self-attention
- multi-head attention
- residual connections
- layer normalization
- feed-forward networks
- vocabulary logits
- cross-entropy loss
- backpropagation
- autoregressive generation

## Architecture

```text
Text
  |
  v
Character tokenizer
  |
  v
Token IDs
  |
  +--> Token Embedding
  |
  +--> Position Embedding
  |
  v
Transformer Block x 2
  |
  +--> LayerNorm
  +--> Masked Multi-Head Self-Attention
  +--> Residual
  +--> LayerNorm
  +--> Feed Forward Network
  +--> Residual
  |
  v
Final LayerNorm
  |
  v
Linear Projection
  |
  v
Vocabulary Logits
```

## 1. Create a virtual environment

```bash
python3 -m venv .venv
source .venv/bin/activate
```

## 2. Install dependencies

```bash
pip install -r requirements.txt
```

## 3. Verify model shapes before training

```bash
python inspect_model.py
```

Expected pattern:

```text
Input shape : torch.Size([2, 8])
Output shape: torch.Size([2, 8, 50])
Probability sum: approximately 1.0
```

## 4. Train TinyGPT

```bash
python train.py
```

The loss should generally decrease.

Training creates:

```text
artifacts/
├── tiny_gpt.pth
└── tokenizer.json
```

## 5. Generate text

```bash
python generate.py --prompt "machine learning" --tokens 200
```

Try different temperatures:

```bash
python generate.py --prompt "transformers " --temperature 0.5
python generate.py --prompt "transformers " --temperature 1.0
```

## Important

This model uses a character-level tokenizer and a tiny dataset. The generated text will not resemble a production LLM.

The purpose is to understand the full pipeline:

```text
text
-> token IDs
-> embeddings
-> transformer
-> logits
-> cross entropy
-> backward()
-> optimizer.step()
```

and generation:

```text
prompt
-> tokenizer
-> transformer
-> last-position logits
-> temperature/top-k
-> sample next token
-> append
-> repeat
```
