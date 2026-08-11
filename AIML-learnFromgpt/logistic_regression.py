import numpy as np


class LogisticRegression:

    def __init__(
        self,
        learning_rate=0.01,
        epochs=5000,
        threshold=0.5,
    ):
        self.learning_rate = learning_rate
        self.epochs = epochs
        self.threshold = threshold

        self.weights = None
        self.bias = 0.0

        self.loss_history = []


    def sigmoid(self, z):
        # Clip avoids overflow for very large values
        z = np.clip(z, -500, 500)

        return 1 / (1 + np.exp(-z))


    def compute_loss(self, y, probabilities):
        # Avoid log(0)
        epsilon = 1e-15

        probabilities = np.clip(
            probabilities,
            epsilon,
            1 - epsilon,
        )

        # L=−[ylog(p)+(1−y)log(1−p)]
        # since checking for array, calculating mean
        loss = -np.mean(
            y * np.log(probabilities)
            +
            (1 - y)
            * np.log(1 - probabilities)
        )

        return loss


    def fit(self, X, y):

        X = np.asarray(
            X,
            dtype=np.float64,
        )

        y = np.asarray(
            y,
            dtype=np.float64,
        )

        number_of_samples = X.shape[0]
        number_of_features = X.shape[1]

        # One weight per feature
        self.weights = np.zeros(
            number_of_features
        )

        self.bias = 0.0

        for epoch in range(self.epochs):

            # ---------------------------------
            # 1. Linear calculation
            #
            # z = w1*x1 + w2*x2 + ... + b
            # ---------------------------------
            # X and weights are single dimentional array, dot producti will do exactly as w1*x1 + w2*x2 + ...
            z = (
                np.dot(X, self.weights)
                + self.bias
            )

            # ---------------------------------
            # 2. Convert to probabilities
            # ---------------------------------

            probabilities = self.sigmoid(z)

            # ---------------------------------
            # 3. Calculate loss
            # ---------------------------------

            loss = self.compute_loss(
                y,
                probabilities,
            )

            self.loss_history.append(loss)

            # ---------------------------------
            # 4. Error
            # ---------------------------------

            error = probabilities - y

            # ---------------------------------
            # 5. Gradients
            # ---------------------------------
            # X.T - transpose of the matrics
            # error has one error per row, dw we need to calculate per feature (per column, example dw(age), dw(salary))
            # what transpose does is 100 rows X 3 cols into 3 rows X 100 cols
            """
            age       → [20, 25, 30, ...]
            salary    → [ 2,  4,  8, ...]
            visits    → [ 1,  2,  5, ...]
            X.T @ error produces
            [
            gradient_for_age,
            gradient_for_salary,
            gradient_for_visits
            ]
            """
            dw = (
                np.dot(
                    X.T,
                    error,
                )
                / number_of_samples
            )

            db = np.mean(error)

            # ---------------------------------
            # 6. Gradient descent
            # ---------------------------------

            self.weights -= (
                self.learning_rate * dw
            )

            self.bias -= (
                self.learning_rate * db
            )

            # Print training progress
            if epoch % 500 == 0:

                print(
                    f"Epoch: {epoch}, "
                    f"Loss: {loss:.6f}"
                )


    def predict_proba(self, X):

        X = np.asarray(
            X,
            dtype=np.float64,
        )

        z = (
            np.dot(X, self.weights)
            + self.bias
        )

        return self.sigmoid(z)


    def predict(self, X):

        probabilities = self.predict_proba(X)

        return (
            probabilities
            >= self.threshold
        ).astype(int)


X = np.array(
    [
        [20, 2, 1],
        [22, 3, 1],
        [25, 4, 2],
        [27, 5, 3],
        [30, 7, 5],
        [32, 8, 6],
        [35, 10, 7],
        [40, 15, 10],
        [45, 20, 12],
        [50, 25, 15],
    ],
    dtype=np.float64,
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
    ]
)


model = LogisticRegression(learning_rate=0.001, epochs=5000,)


model.fit(X, y,)


print( "Weights:", model.weights,)

print("Bias:", model.bias,)

customer = np.array(
    [
        [34, 9, 6]
    ]
)


probability = model.predict_proba(customer)[0]


prediction = model.predict(customer)[0]


print( "Probability:",probability,)

print("Prediction:", prediction,)