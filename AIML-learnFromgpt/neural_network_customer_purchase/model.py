import torch.nn as nn


class PurchaseModel(nn.Module):

    def __init__(self):
        super().__init__()

        self.network = nn.Sequential(
            nn.Linear(3, 8),
            nn.ReLU(),

            nn.Linear(8, 4),
            nn.ReLU(),

            nn.Linear(4, 1),
        )
    # since we inherited nn.Module, we need to define this method
    # when we invoke model object like a function
    # model(X_train) - this becomes model.__call__(X_train) which calls model.forward(X_train)
    def forward(self, x):
        return self.network(x)