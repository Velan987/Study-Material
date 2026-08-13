from pathlib import Path

import joblib
import numpy as np
import pandas as pd
import torch
import torch.nn as nn

from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

from model import PurchaseModel


DATA_PATH = Path("data/customers.csv")
ARTIFACT_DIR = Path("artifacts")

# contains learned neural-network parameters
MODEL_PATH = ARTIFACT_DIR / "model.pth"
SCALER_PATH = ARTIFACT_DIR / "scaler.joblib"


def main():

    # ---------------------------------
    # 1. Load data
    # ---------------------------------

    data = pd.read_csv(DATA_PATH)

    X = data[
        [
            "age",
            "salary",
            "visits",
        ]
    ].values.astype(np.float32)

    y = data[
        "bought"
    ].values.astype(np.float32)

    # ---------------------------------
    # 2. Train/Test Split
    # ---------------------------------

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.25,
        random_state=42,
    )

    # ---------------------------------
    # 3. Scaling
    # ---------------------------------

    scaler = StandardScaler()

    X_train = scaler.fit_transform(
        X_train
    )

    X_test = scaler.transform(
        X_test
    )

    # ---------------------------------
    # 4. Convert to tensors
    # ---------------------------------

    X_train = torch.tensor(
        X_train,
        dtype=torch.float32,
    )

    X_test = torch.tensor(
        X_test,
        dtype=torch.float32,
    )
# network returns one output per customer, so target shape should be [number_of_customers, 1]
    y_train = torch.tensor(
        y_train,
        dtype=torch.float32,
    ).reshape(-1, 1)

    y_test = torch.tensor(
        y_test,
        dtype=torch.float32,
    ).reshape(-1, 1)

    # ---------------------------------
    # 5. Create model
    # ---------------------------------

    model = PurchaseModel()

    # ---------------------------------
    # 6. Loss
    # ---------------------------------

    loss_function = nn.BCEWithLogitsLoss()

    # ---------------------------------
    # 7. Optimizer
    # ---------------------------------

    optimizer = torch.optim.Adam(
        model.parameters(),
        lr=0.01,
    )

    # ---------------------------------
    # 8. Training
    # ---------------------------------

    epochs = 1000
# this tells pytorch We are training, not evaluating.
    model.train()

    for epoch in range(epochs):
        # clear previous gradients
        optimizer.zero_grad()
        # model object is invoked like a function, pytorch will invoke forward method in model class
        logits = model(X_train )

        loss = loss_function(
            logits,
            y_train,
        )
        # backpropagation - calculates gradients
        loss.backward()
        # update parameters with gradients
        optimizer.step()

        if epoch % 100 == 0:
            print(
                f"Epoch {epoch:4d} | "
                f"Loss {loss.item():.4f}"
            )

    # ---------------------------------
    # 9. Evaluation
    # ---------------------------------
# this tells pytorch We are evaluating, not training.
    model.eval()

    with torch.no_grad():

        logits = model(X_test)

        probabilities = torch.sigmoid(logits)

        predictions = (probabilities >= 0.5).float()

    accuracy = accuracy_score(
        # convert y_test from pytorch format to numpy format
        y_test.numpy(),
        predictions.numpy(),
    )

    print(
        f"\nAccuracy: {accuracy:.4f}"
    )

    # ---------------------------------
    # 10. Save artifacts
    # ---------------------------------

    ARTIFACT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    torch.save(
        # learned neural network parameter
        model.state_dict(),
        MODEL_PATH,
    )

    joblib.dump(
        scaler,
        SCALER_PATH,
    )

    print(
        "\nSaved:"
    )

    print(MODEL_PATH)
    print(SCALER_PATH)


if __name__ == "__main__":
    main()