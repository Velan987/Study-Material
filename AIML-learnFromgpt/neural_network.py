import numpy as np
import torch
import torch.nn as nn

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler


# --------------------------------------------------
# 1. Dataset
# --------------------------------------------------

X = np.array(
    [
        [22, 3, 1],
        [24, 4, 2],
        [26, 5, 2],
        [28, 6, 3],
        [30, 7, 4],
        [32, 8, 5],
        [35, 10, 6],
        [38, 12, 7],
        [42, 15, 9],
        [45, 18, 11],
        [48, 20, 12],
        [52, 25, 15],
    ],
    dtype=np.float32,
)

y = np.array(
    [
        0,
        0,
        0,
        0,
        0,
        1,
        1,
        1,
        1,
        1,
        1,
        1,
    ],
    dtype=np.float32,
)


# --------------------------------------------------
# 2. Train/Test Split
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
)


# --------------------------------------------------
# 3. Scaling
# --------------------------------------------------

scaler = StandardScaler()

# for training data alone will do fit_transform
X_train = scaler.fit_transform(
    X_train
)

# for test data will do transform alone - this avoids data leakage
X_test = scaler.transform(
    X_test
)


# --------------------------------------------------
# 4. Convert to tensors
# --------------------------------------------------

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


# --------------------------------------------------
# 5. Model
# --------------------------------------------------

class PurchaseModel(nn.Module):

    def __init__(self):
        super().__init__()
        # run every step sequentially
        self.network = nn.Sequential(
            # first layer - 3 input params with 8 neurons
            nn.Linear(3, 8),    # linear part
            # activation function 
            nn.ReLU(),      # non linear part
            # second layer - 8 input(output from first layer), 4 neurons
            nn.Linear(8, 4),

            nn.ReLU(),
            # third layer - 4 input(output from second layer), 1 neuron
            nn.Linear(4, 1),
        )
    # since we inherited nn.Module, we need to define this method
    # when we invoke model object like a function
    # model(X_train) - this becomes model.__call__(X_train) which calls model.forward(X_train)
    def forward(self, x):

        return self.network(x)


model = PurchaseModel()


# --------------------------------------------------
# 6. Loss
# --------------------------------------------------

loss_function = nn.BCEWithLogitsLoss()


# --------------------------------------------------
# 7. Optimizer
# --------------------------------------------------
# adam is an optimizer which takes gradients and update weights and biases.
# adam is more advanced gradient-based optimizer
optimizer = torch.optim.Adam(
    # in this example we have 3 layers
    # layer 1 - 3 *8 weight + 8 bias - 32 param
    # layer 2 - 8 * 4 weight + 4 bias - 36 params
    # layer 3 - 4 * 1 weight + 1 bias - 5 params
    # total 73 params - Adam updates them
    model.parameters(),
    lr=0.01,
)


# --------------------------------------------------
# 8. Training
# --------------------------------------------------

epochs = 1000

for epoch in range(epochs):
    # clear previous gradients
    optimizer.zero_grad()
    # forward propagation
    logits = model(
        X_train
    )

    loss = loss_function(
        logits,
        y_train,
    )
    # backpropagation - calculates gradient for all 73 params( in this example)
    loss.backward()
    # adam optimizer which updates the parameters
    optimizer.step()

    if epoch % 100 == 0:

        print(
            f"Epoch {epoch:4d} | "
            f"Loss {loss.item():.4f}"
        )


# --------------------------------------------------
# 9. Evaluation
# --------------------------------------------------
# this tells pytorch We are evaluating, not training.
model.eval()
# during evaluation we dont need gradients
with torch.no_grad():

    test_logits = model(
        X_test
    )

    probabilities = torch.sigmoid(
        test_logits
    )

    predictions = (
        probabilities >= 0.5
    ).float()

    accuracy = (
        predictions == y_test
    ).float().mean()

    print(
        "\nAccuracy:",
        accuracy.item()
    )

    print(
        "\nProbabilities:"
    )

    print(
        probabilities
    )

    print(
        "\nPredictions:"
    )

    print(
        predictions
    )