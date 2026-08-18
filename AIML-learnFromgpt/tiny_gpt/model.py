
import torch
import torch.nn as nn

from config import (
    D_MODEL,
    NUM_HEADS,
    NUM_LAYERS,
    MAX_SEQUENCE_LENGTH,
    FFN_MULTIPLIER,
)


class TransformerBlock(nn.Module):
    def __init__(self, d_model: int, num_heads: int):
        super().__init__()

        self.norm1 = nn.LayerNorm(d_model)

        self.attention = nn.MultiheadAttention(
            embed_dim=d_model,
            num_heads=num_heads,
            batch_first=True,
        )

        self.norm2 = nn.LayerNorm(d_model)

        self.ffn = nn.Sequential(
            nn.Linear(d_model, d_model * FFN_MULTIPLIER),
            nn.GELU(),
            nn.Linear(d_model * FFN_MULTIPLIER, d_model),
        )

    def forward(self, x):
        sequence_length = x.size(1)

        causal_mask = torch.triu(
            torch.ones(
                sequence_length,
                sequence_length,
                device=x.device,
                dtype=torch.bool,
            ),
            diagonal=1,
        )

        normalized = self.norm1(x)

        attention_output, _ = self.attention(
            normalized,
            normalized,
            normalized,
            attn_mask=causal_mask,
            need_weights=False,
        )

        x = x + attention_output
        x = x + self.ffn(self.norm2(x))

        return x


class TinyGPT(nn.Module):
    def __init__(self, vocab_size: int):
        super().__init__()

        self.vocab_size = vocab_size

        self.token_embedding = nn.Embedding(
            vocab_size,
            D_MODEL,
        )

        self.position_embedding = nn.Embedding(
            MAX_SEQUENCE_LENGTH,
            D_MODEL,
        )

        self.blocks = nn.ModuleList(
            [
                TransformerBlock(D_MODEL, NUM_HEADS)
                for _ in range(NUM_LAYERS)
            ]
        )

        self.final_norm = nn.LayerNorm(D_MODEL)

        self.output = nn.Linear(
            D_MODEL,
            vocab_size,
        )

    def forward(self, tokens):
        _, sequence_length = tokens.shape

        if sequence_length > MAX_SEQUENCE_LENGTH:
            raise ValueError(
                f"Sequence length {sequence_length} exceeds "
                f"MAX_SEQUENCE_LENGTH={MAX_SEQUENCE_LENGTH}"
            )

        positions = torch.arange(
            sequence_length,
            device=tokens.device,
        )

        x = (
            self.token_embedding(tokens)
            + self.position_embedding(positions)
        )

        for block in self.blocks:
            x = block(x)

        x = self.final_norm(x)

        logits = self.output(x)

        return logits
