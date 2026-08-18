
import torch

from config import MAX_SEQUENCE_LENGTH
from model import TinyGPT


def main():
    vocab_size = 50
    model = TinyGPT(vocab_size=vocab_size)

    tokens = torch.randint(
        low=0,
        high=vocab_size,
        size=(2, 8),
    )

    logits = model(tokens)

    print("Input shape :", tokens.shape)
    print("Output shape:", logits.shape)

    assert logits.shape == (
        2,
        8,
        vocab_size,
    )

    probabilities = torch.softmax(
        logits[:, -1, :],
        dim=-1,
    )

    print(
        "Probability sum:",
        probabilities[0].sum().item(),
    )

    total_parameters = sum(
        p.numel()
        for p in model.parameters()
    )

    print(
        "Trainable parameters:",
        total_parameters,
    )

    print(
        "Maximum sequence length:",
        MAX_SEQUENCE_LENGTH,
    )


if __name__ == "__main__":
    main()
