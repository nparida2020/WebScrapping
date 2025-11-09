import pickle
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.linear_model import LinearRegression


iris = load_iris()
X = iris.data
y = iris.target #Labels are: 0: Setosa 1: Versicolor 2: Virginica


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
model = RandomForestClassifier()
model_liner = LinearRegression()
model_logistic = LogisticRegression()

model_liner.fit(X_train, y_train)
model_logistic.fit(X_train, y_train)
model.fit(X_train, y_train)

with open("iris_model_random.pkl", "wb") as f:
    pickle.dump(model, f)

with open("iris_model_linear.pkl", "wb") as f:
    pickle.dump(model_liner, f)

with open("iris_model_logestic.pkl", "wb") as f:
    pickle.dump(model_logistic, f)