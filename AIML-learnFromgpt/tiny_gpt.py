import torch
import torch.nn as nn
import torch.nn.functional as F


# possible token in vocabulary, final output = 50000 logits
VOCAB_SIZE = 50_000
# every token is represented using 128 number
# for position also will use same variable so that addition can be done (token_embedding + position_embedding)
D_MODEL = 128
# 4 attention heads
# each head gets 128/4 = 32 dimensions
NUM_HEADS = 4
# transformer blocks
NUM_LAYERS = 2
# positional embedding's table size - it will have 0 to 127
# this means one sentence can have only 128 tokens, can not have more than that
MAX_SEQUENCE_LENGTH = 128


class TransformerBlock(nn.Module):

    def __init__(
        self,
        d_model,  # embedding size
        num_heads,  # attention heads
    ):
        super().__init__()
        """
        this creates layer normalization, if input shape is (batch_size, sequence_length, d_model) for example(32,100,512) then
        layerNorm normalizes each tokens 512 dimensional vector.
        this block uses LayerNorm --> Attention, instead of Attention --> LayerNorm
        that is called a pre-norm Transformer
        """
        self.norm1 = nn.LayerNorm(d_model)
        # creates multi head attention
        self.attention = nn.MultiheadAttention(
            embed_dim=d_model,
            num_heads=num_heads,
            batch_first=True,
        )
        # creates layer normalization
        self.norm2 = nn.LayerNorm(d_model)
        # creates Feed forward network
        self.ffn = nn.Sequential(
            # suppose d_model = 128 then 128 --> 512 --> GELU --> 128
            # Expand → nonlinear processing → return to model dimension.
            # why expand to 4 * d_model? because FFn gives each token more representational capacity
            nn.Linear(
                d_model,
                d_model * 4,
            ),
            nn.GELU(),  # activation function for non linearity
            # 512 --> 128
            # why return to 128? because we need residual connection. x = x + ffn_output
            # both sensors must have same shape
            nn.Linear(
                d_model * 4,
                d_model,
            ),
        )

    def forward(self, x):

        sequence_length = x.size(1)
        # casual attention masking
        mask = torch.triu(
            # torch.ones(4,4) creates an 4X4 matrics with all values as 1
            torch.ones(
                sequence_length,
                sequence_length,
                device=x.device,
            ),
            # torch.triu(..., diagonal=1) - keeps values above the main diagonal as 1 others 0
            diagonal=1,
        ).bool()  # converts 0 to False and 1 to True
        # in pyTorch attention masks True=blocked, False=allowed, so token 2 can attend to token 1 and 2, but not 3 or 4.

        # this applies first LayerNorm
        normalized = self.norm1(x)

        # this applies multi head attention, attention expects query, key, value. here all 3 are same. thats why normalized given 3 times
        attention_output, _ = self.attention(
            normalized,  # Q
            normalized,  # K
            normalized,  # V
            attn_mask=mask,
            need_weights=False,
        )
        # residual connection
        # new representation =old representation+information learned from attention
        x = x + attention_output

        # second LayerNorm then FFN then residual connection
        x = x + self.ffn(
            self.norm2(x)
        )

        return x


class TinyGPT(nn.Module):

    def __init__(self):
        super().__init__()

        self.token_embedding = nn.Embedding(
            VOCAB_SIZE,
            D_MODEL,  # token embedding vector length
        )

        self.position_embedding = nn.Embedding(
            MAX_SEQUENCE_LENGTH,  # positional embedding table length
            D_MODEL,  # position embedding vector length
        )

        self.blocks = nn.ModuleList(
            [
                TransformerBlock(
                    D_MODEL,
                    NUM_HEADS,
                )
                for _ in range(NUM_LAYERS)  # if we configured num_layers=2 then it will create 2 transformer blocks
            ]
        )

        self.final_norm = nn.LayerNorm(
            D_MODEL
        )

        self.output = nn.Linear(
            D_MODEL,
            VOCAB_SIZE,
        )

    def forward(self, tokens):

        _, sequence_length = tokens.shape

        positions = torch.arange(
            sequence_length,
            device=tokens.device,
        )

        x = (
            self.token_embedding(tokens)
            +
            self.position_embedding(positions)
        )
        # pass input to all transformers block
        for block in self.blocks:
            x = block(x)

        x = self.final_norm(x)

        logits = self.output(x)

        return logits


if __name__ == "__main__":

    model = TinyGPT()
    # gradient descent
    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=0.001,
    )
    """
    Let's use a tiny artificial token sequence:
    10 → I
    25 → love
    48 → machine
    91 → learning

    Input:
    I love machine

    Target:
    love machine learning
    """
    inputs = torch.tensor(
        [
            [10, 25, 48]
        ],
        dtype=torch.long,
    )

    targets = torch.tensor(
        [
            [25, 48, 91]
        ],
        dtype=torch.long,
    )

    # -------------------------------
    # Verify forward pass
    # -------------------------------

    logits = model(inputs)  # invoking model object as function internally trigger pytorch to invoke forward method

    print(
        "Input shape:",
        inputs.shape,
    )

    print(
        "Logits shape:",
        logits.shape,
    )

    # -------------------------------
    # Training
    # -------------------------------

    for epoch in range(100):

        optimizer.zero_grad()

        logits = model(inputs)

        loss = F.cross_entropy(
            logits.reshape(
                -1,
                VOCAB_SIZE,
            ),
            targets.reshape(-1),
        )

        loss.backward()  # gradient calculation

        optimizer.step()  # gradient descent

        if epoch % 10 == 0:

            print(
                f"Epoch {epoch:3d}"
                f" | Loss {loss.item():.4f}"
            )

    # -------------------------------
    # Evaluation
    # -------------------------------

    model.eval()

    with torch.no_grad():

        logits = model(inputs)

        predictions = torch.argmax(
            logits,
            dim=-1,
        )

    print(
        "\nInput:"
    )

    print(inputs)

    print(
        "\nExpected:"
    )

    print(targets)

    print(
        "\nPredicted:"
    )

    print(predictions)