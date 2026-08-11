import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

from sklearn.tree import plot_tree
import matplotlib.pyplot as plt


data = pd.DataFrame({
    "Age":[20,22,25,35,40,45],
    "Salary":[2,3,4,10,12,15],
    "Bought":[0,0,0,1,1,1]
})

X = data[
    [
        "Age",
        "Salary",
    ]
]

y = data["Bought"]

X_train, X_test, y_train, y_test = train_test_split( X, y, test_size=0.2, random_state=42)

model = DecisionTreeClassifier(random_state=42)

model.fit(X_train, y_train)

predictions = model.predict(X_test)

accuracy = accuracy_score(y_test, predictions)

print(accuracy)

plt.figure(figsize=(10,6))

plot_tree (model, feature_names=["Age", "Salary"], class_names=["No", "Yes"], filled= True)

plt.show()