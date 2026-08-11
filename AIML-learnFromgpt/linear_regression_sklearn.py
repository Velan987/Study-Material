import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error


def main() -> None:
    # X must be two-dimensional:
    """
    X = [
    [1],
    [2],
    [3],
    [4],
    [5],
    ]
    Because scikit-learn thinks of data like a table:

    Rows    = training examples
    Columns = features

    Here we have:

    5 examples
    1 feature

    So the shape is:

    (5, 1)
    """
    # 5 training examples and 1 feature
    X_train = np.array(
        [
            [1],
            [2],
            [3],
            [4],
            [5],
        ],
        dtype=np.float64,
    )

    y_train = np.array(
        [3, 5, 7, 9, 11],
        dtype=np.float64,
    )

    # Create the model
    model = LinearRegression()

    # Train the model
    model.fit(X_train, y_train)

    # Learned parameters
    print("learned params:", model.coef_)
    print("Weight:", model.coef_[0])
    print("Bias:", model.intercept_)

    # Test with new inputs
    X_test = np.array(
        [
            [6],
            [7],
            [8],
        ],
        dtype=np.float64,
    )

    predictions = model.predict(X_test)

    print("\nPredictions:")

    for features, prediction in zip(X_test, predictions):
        x = features[0]
        print(f"x = {x:.0f}, predicted y = {prediction:.4f}")

    # Evaluate on training data
    training_predictions = model.predict(X_train)

    mse = mean_squared_error(
        y_train,
        training_predictions,
    )

    print("\nTraining MSE:", mse)


if __name__ == "__main__":
    main()