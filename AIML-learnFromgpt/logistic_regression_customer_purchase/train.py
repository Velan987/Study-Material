from pathlib import Path

import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


DATA_PATH = Path("data/customer_purchase.csv")

PIPELINE_PATH = Path(
    "artifacts/customer_purchase_pipeline.joblib"
)


def main():

    data = pd.read_csv(DATA_PATH)

    X = data[
        [
            "age",
            "salary",
            "visits",
        ]
    ]

    y = data["bought"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42,
    )

    """
    Apply StandardScaler() to the columns age, salary, and visits, and call this preprocessing block "num".
    Why this is useful:
    age, salary, and visits have very different ranges.
    salary may be thousands, while visits may be small.
    Scaling prevents large-number columns like salary from dominating the logistic regression model.
    Example:
    salary: 30000, 50000, 100000
    becomes something like:
    -0.9, -0.3, 1.2
    """
    preprocessor = ColumnTransformer(
        transformers=[
            (
                "num",
            
                StandardScaler(),
                [
                    "age",
                    "salary",
                    "visits",
                ],
            )
        ]
    )

    pipeline = Pipeline(
        steps=[
            (
                "preprocessor",
                preprocessor,
            ),
            (
                "model",
                LogisticRegression(),
            ),
        ]
    )

    pipeline.fit(
        X_train,
        y_train,
    )

    predictions = pipeline.predict(
        X_test
    )

    print(
        "Accuracy:",
        accuracy_score(
            y_test,
            predictions,
        ),
    )

    print(
        "Precision:",
        precision_score(
            y_test,
            predictions,
        ),
    )

    print(
        "Recall:",
        recall_score(
            y_test,
            predictions,
        ),
    )

    print(
        "F1:",
        f1_score(
            y_test,
            predictions,
        ),
    )

    PIPELINE_PATH.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    joblib.dump(
        pipeline,
        PIPELINE_PATH,
    )


if __name__ == "__main__":
    main()