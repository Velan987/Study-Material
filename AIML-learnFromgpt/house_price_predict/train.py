from pathlib import Path

import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import (
    OneHotEncoder,
    StandardScaler,
)


DATA_PATH = Path("data/house_prices.csv")

ARTIFACT_DIR = Path("artifacts")

PIPELINE_PATH = (
    ARTIFACT_DIR
    / "house_price_pipeline.joblib"
)


def main() -> None:

    # -----------------------------------------
    # 1. Load dataset
    # -----------------------------------------

    data = pd.read_csv(DATA_PATH)

    print("\nDataset:")
    print(data.head())

    print("\nDataset information:")
    print(data.info())

    print("\nMissing values:")
    print(data.isnull().sum())

    # -----------------------------------------
    # 2. Features and target
    # -----------------------------------------

    feature_columns = [
        "size",
        "bedrooms",
        "age",
        "city",
    ]

    X = data[feature_columns]

    y = data["price"]

    # -----------------------------------------
    # 3. Train-test split
    # -----------------------------------------

    (
        X_train,
        X_test,
        y_train,
        y_test,
    ) = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
    )

    # -----------------------------------------
    # 4. Define feature types
    # -----------------------------------------

    numeric_features = [
        "size",
        "bedrooms",
        "age",
    ]

    categorical_features = [
        "city",
    ]

    # -----------------------------------------
    # 5. Numeric preprocessing
    # -----------------------------------------

    numeric_transformer = Pipeline(
        steps=[
            (
                "scaler",  # name of the step - we can give any meaningful name
                StandardScaler(),
            ),
        ]
    )

    # -----------------------------------------
    # 6. Categorical preprocessing
    # -----------------------------------------

    categorical_transformer = Pipeline(
        steps=[
            (
                "encoder",  # name of the step
                OneHotEncoder(
                    handle_unknown="ignore"
                ),
            ),
        ]
    )

    # -----------------------------------------
    # 7. Combine preprocessing
    # -----------------------------------------

    preprocessor = ColumnTransformer(
        transformers=[
            (
                "numeric",   # name of the step
                numeric_transformer,
                numeric_features,
            ),
            (
                "categorical",  # name of the step
                categorical_transformer,
                categorical_features,
            ),
        ]
    )

    # -----------------------------------------
    # 8. Full ML pipeline
    # -----------------------------------------

    pipeline = Pipeline(
        steps=[
            (
                "preprocessor",  # name of the step
                preprocessor,
            ),
            (
                "model",  # name of the step
                LinearRegression(),
            ),
        ]
    )

    # -----------------------------------------
    # 9. Train
    # -----------------------------------------

    pipeline.fit(
        X_train,
        y_train,
    )

    # -----------------------------------------
    # 10. Predict test data
    # -----------------------------------------

    predictions = pipeline.predict(
        X_test
    )

    # -----------------------------------------
    # 11. Evaluate
    # -----------------------------------------

    mae = mean_absolute_error(
        y_test,
        predictions,
    )

    mse = mean_squared_error(
        y_test,
        predictions,
    )

    rmse = mse ** 0.5

    r2 = r2_score(
        y_test,
        predictions,
    )

    print("\nModel Evaluation")
    print("----------------")
    print(f"MAE  : {mae:.4f}")
    print(f"MSE  : {mse:.4f}")
    print(f"RMSE : {rmse:.4f}")
    print(f"R2   : {r2:.4f}")

    print("\nActual vs Predicted")

    comparison = pd.DataFrame(
        {
            "actual": y_test.values,
            "predicted": predictions,
        }
    )

    print(comparison)

    # -----------------------------------------
    # 12. Save pipeline
    # -----------------------------------------

    ARTIFACT_DIR.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(
        pipeline,
        PIPELINE_PATH,
    )

    print(
        f"\nSaved pipeline to "
        f"{PIPELINE_PATH}"
    )


if __name__ == "__main__":
    main()