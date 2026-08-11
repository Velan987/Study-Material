from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray


class LinearRegression:
    def __init__(
        self,
        learning_rate: float = 0.01,
        epochs: int = 1_000,
        print_every: int = 100,
    ) -> None:
        if learning_rate <= 0:
            raise ValueError("learning_rate must be greater than 0.")

        if epochs <= 0:
            raise ValueError("epochs must be greater than 0.")

        self.learning_rate = learning_rate
        self.epochs = epochs
        self.print_every = print_every

        # Learned model parameters
        self.w: float = 0.0
        self.b: float = 0.0

        # Stores the loss from every epoch
        self.loss_history: list[float] = []

        # Indicates whether fit() has been called
        self.is_fitted: bool = False

    def fit(self, X: ArrayLike, y: ArrayLike) -> "LinearRegression":
        X_array = np.asarray(X, dtype=np.float64).reshape(-1)
        y_array = np.asarray(y, dtype=np.float64).reshape(-1)

        if X_array.size == 0:
            raise ValueError("Training data cannot be empty.")

        if X_array.shape[0] != y_array.shape[0]:
            raise ValueError("X and y must contain the same number of values.")

        if not np.all(np.isfinite(X_array)):
            raise ValueError("X contains NaN or infinite values.")

        if not np.all(np.isfinite(y_array)):
            raise ValueError("y contains NaN or infinite values.")

        number_of_samples = X_array.shape[0]

        # Starting parameter values
        self.w = 0.0
        self.b = 0.0
        self.loss_history.clear()

        for epoch in range(self.epochs):
            # 1. Predict all training values at once
            predictions = self.w * X_array + self.b

            # 2. Calculate error for every training sample
            errors = predictions - y_array

            # 3. Calculate Mean Squared Error for monitoring
            loss = float(np.mean(errors**2))
            self.loss_history.append(loss)

            # Stop if training becomes numerically unstable
            if not np.isfinite(loss):
                raise RuntimeError(
                    "Training became unstable. Try a smaller learning rate."
                )

            # 4. Calculate average gradients
            # for single element dw = 2*(wx+b -y)*x - since it is an array we are doing average
            dw = (2.0 / number_of_samples) * np.sum(errors * X_array)
            db = (2.0 / number_of_samples) * np.sum(errors)

            # Equivalent shorter forms:
            # dw = np.mean(2.0 * errors * X_array)
            # db = np.mean(2.0 * errors)

            # 5. Update the parameters
            self.w -= self.learning_rate * dw
            self.b -= self.learning_rate * db

            if (
                self.print_every > 0
                and (
                    epoch % self.print_every == 0
                    or epoch == self.epochs - 1
                )
            ):
                print(
                    f"Epoch {epoch:4d} | "
                    f"Loss {loss:.8f} | "
                    f"w {self.w:.6f} | "
                    f"b {self.b:.6f}"
                )

        self.is_fitted = True
        return self

    def predict(self, X: ArrayLike) -> NDArray[np.float64]:
        if not self.is_fitted:
            raise RuntimeError("Call fit() before predict().")

        X_array = np.asarray(X, dtype=np.float64)
        return self.w * X_array + self.b

    def score_mse(self, X: ArrayLike, y: ArrayLike) -> float:
        """Calculate Mean Squared Error on any dataset."""
        y_array = np.asarray(y, dtype=np.float64)
        predictions = self.predict(X)

        if predictions.shape != y_array.shape:
            raise ValueError("X and y have incompatible shapes.")

        return float(np.mean((predictions - y_array) ** 2))


def main() -> None:
    # Relationship: y = 2x + 1
    X_train = np.array([1, 2, 3, 4, 5], dtype=np.float64)
    y_train = np.array([3, 5, 7, 9, 11], dtype=np.float64)

    model = LinearRegression(
        learning_rate=0.01,
        epochs=1_000,
        print_every=100,
    )

    model.fit(X_train, y_train)

    print("\nLearned model")
    print(f"w = {model.w:.6f}")
    print(f"b = {model.b:.6f}")

    # Predict multiple values together
    X_test = np.array([6, 7, 8], dtype=np.float64)
    predictions = model.predict(X_test)

    print("\nPredictions")
    for x, prediction in zip(X_test, predictions):
        print(f"x = {x:.0f}, predicted y = {prediction:.4f}")

    training_mse = model.score_mse(X_train, y_train)
    print(f"\nTraining MSE = {training_mse:.10f}")


if __name__ == "__main__":
    main()