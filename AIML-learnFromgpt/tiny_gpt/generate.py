
import argparse

import torch

from config import (
    MAX_SEQUENCE_LENGTH,
    MODEL_PATH,
    TOKENIZER_PATH,
)
from model import TinyGPT
from tokenizer import CharTokenizer


def sample_next_token(
    logits,
    temperature=0.8,
    top_k=20,
):
    if temperature <= 0:
        return torch.argmax(
            logits,
            dim=-1,
            keepdim=True,
        )

    logits = logits / temperature

    if top_k is not None:
        k = min(top_k, logits.size(-1))

        values, _ = torch.topk(
            logits,
            k=k,
            dim=-1,
        )

        threshold = values[:, -1].unsqueeze(-1)

        logits = torch.where(
            logits < threshold,
            torch.full_like(
                logits,
                float("-inf"),
            ),
            logits,
        )

    probabilities = torch.softmax(
        logits,
        dim=-1,
    )

    return torch.multinomial(
        probabilities,
        num_samples=1,
    )


def main():
    parser = argparse.ArgumentParser()

    parser.add_argument(
        "--prompt",
        default="machine learning",
    )

    parser.add_argument(
        "--tokens",
        type=int,
        default=200,
    )

    parser.add_argument(
        "--temperature",
        type=float,
        default=0.8,
    )

    parser.add_argument(
        "--top-k",
        type=int,
        default=20,
    )

    args = parser.parse_args()

    if torch.backends.mps.is_available():
        device = "mps"
    elif torch.cuda.is_available():
        device = "cuda"
    else:
        device = "cpu"

    tokenizer = CharTokenizer.load(
        TOKENIZER_PATH
    )

    checkpoint = torch.load(
        MODEL_PATH,
        map_location=device,
    )

    model = TinyGPT(
        vocab_size=checkpoint["vocab_size"]
    ).to(device)

    model.load_state_dict(
        checkpoint["model_state_dict"]
    )

    model.eval()

    token_ids = tokenizer.encode(
        args.prompt
    )

    if not token_ids:
        raise ValueError(
            "Prompt contains no characters known to the tokenizer."
        )

    generated = torch.tensor(
        [token_ids],
        dtype=torch.long,
        device=device,
    )

    with torch.no_grad():
        for _ in range(args.tokens):
            context = generated[
                :,
                -MAX_SEQUENCE_LENGTH:,
            ]

            logits = model(context)

            next_logits = logits[
                :,
                -1,
                :,
            ]

            next_token = sample_next_token(
                next_logits,
                temperature=args.temperature,
                top_k=args.top_k,
            )

            generated = torch.cat(
                [generated, next_token],
                dim=1,
            )

    output = tokenizer.decode(
        generated[0].tolist()
    )

    print(output)


if __name__ == "__main__":
    main()
