
from pathlib import Path
import random

import torch
import torch.nn.functional as F

from config import (
    BATCH_SIZE,
    DATA_PATH,
    EPOCHS,
    LEARNING_RATE,
    MAX_SEQUENCE_LENGTH,
    MODEL_PATH,
    TOKENIZER_PATH,
)
from model import TinyGPT
from tokenizer import CharTokenizer


def build_batch(token_ids, batch_size, sequence_length, device):
    max_start = len(token_ids) - sequence_length - 1

    if max_start < 0:
        raise ValueError(
            "Training text is too short for MAX_SEQUENCE_LENGTH. "
            "Add more text or reduce MAX_SEQUENCE_LENGTH."
        )

    xs = []
    ys = []

    for _ in range(batch_size):
        start = random.randint(0, max_start)
        chunk = token_ids[start : start + sequence_length + 1]
        xs.append(chunk[:-1])
        ys.append(chunk[1:])

    x = torch.tensor(xs, dtype=torch.long, device=device)
    y = torch.tensor(ys, dtype=torch.long, device=device)

    return x, y


def main():
    torch.manual_seed(42)
    random.seed(42)

    if torch.backends.mps.is_available():
        device = "mps"
    elif torch.cuda.is_available():
        device = "cuda"
    else:
        device = "cpu"

    print("Device:", device)

    text = Path(DATA_PATH).read_text()

    tokenizer = CharTokenizer()
    tokenizer.fit(text)
    tokenizer.save(TOKENIZER_PATH)

    token_ids = tokenizer.encode(text)

    print("Characters:", len(text))
    print("Vocabulary size:", tokenizer.vocab_size)

    model = TinyGPT(
        vocab_size=tokenizer.vocab_size
    ).to(device)

    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=LEARNING_RATE,
    )

    sequence_length = min(
        MAX_SEQUENCE_LENGTH,
        len(token_ids) - 1,
    )

    model.train()

    for epoch in range(1, EPOCHS + 1):
        x, y = build_batch(
            token_ids,
            BATCH_SIZE,
            sequence_length,
            device,
        )

        optimizer.zero_grad()

        logits = model(x)

        loss = F.cross_entropy(
            logits.reshape(-1, tokenizer.vocab_size),
            y.reshape(-1),
        )

        loss.backward()

        torch.nn.utils.clip_grad_norm_(
            model.parameters(),
            max_norm=1.0,
        )

        optimizer.step()

        if epoch == 1 or epoch % 25 == 0:
            print(
                f"Epoch {epoch:4d} | "
                f"Loss {loss.item():.4f}"
            )

    Path(MODEL_PATH).parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    torch.save(
        {
            "model_state_dict": model.state_dict(),
            "vocab_size": tokenizer.vocab_size,
        },
        MODEL_PATH,
    )

    print("Saved model:", MODEL_PATH)
    print("Saved tokenizer:", TOKENIZER_PATH)


if __name__ == "__main__":
    main()
