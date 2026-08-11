
from pathlib import Path
import joblib
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score,precision_score,recall_score,f1_score

DATA=Path("data/employee_attrition.csv")
OUT=Path("artifacts/employee_attrition.joblib")

df=pd.read_csv(DATA)
X=df[["age","salary","years_at_company","satisfaction","overtime"]]
y=df["left_company"]

X_train,X_test,y_train,y_test=train_test_split(X,y,test_size=0.2,random_state=42)

pre=ColumnTransformer([
 ("cat",OneHotEncoder(handle_unknown="ignore"),["overtime"]),  # Encode categorical features as a one-hot numeric array.
], remainder="passthrough")

pipe=Pipeline([
 ("preprocessor",pre),
 ("model",RandomForestClassifier(n_estimators=100,random_state=42))  # n_estimators - number of decision trees
])

pipe.fit(X_train,y_train)
pred=pipe.predict(X_test)
print("Accuracy:",accuracy_score(y_test,pred))
print("Precision:",precision_score(y_test,pred))
print("Recall:",recall_score(y_test,pred))
print("F1:",f1_score(y_test,pred))
OUT.parent.mkdir(exist_ok=True)
joblib.dump(pipe,OUT)
print("Saved:",OUT)
