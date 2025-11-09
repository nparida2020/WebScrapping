
Project : FastAPI -based Machine learning web app to predict the species or class of iris data set using RandomForestClassifier

project : Directory Structure of the project

web-app/
│── app/
│   ├── app.py                # FastAPI application 
│   ├── iris_model.pkl         # Pre Trained Machine Learning model
│   ├── templates/             # HTML templates
│   │   ├── index.html         # HTML form to accept input
│   │   ├── result.html        # HTML page to display Prediction result
│   ├── static/                # CSS, JS, images
│       ├── styles.css         # Custom styling for the HTML form and label,button


1. Part 1 — Trainimg the model

2. Part 2 — Model App

3. Part 3 — HTML Form

4. Part 4 — Response HTML

5. Part 5 — HTM Style CSS

6. Running the Application



1. Part I :Training Model -file training.py

Let’s start with a simple ML model. For this example, we’ll use the Iris dataset to predict the species of a flower based on input features. Create a Python script (model_training.py) for training and saving the model.

Import Necessary Libraries:

import pickle
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.linear_model import LoinearRegression


  
Load the Iris Dataset:

iris = load_iris()
X = iris.data
y = iris.target

iris = load_iris():

    Loads the Iris dataset as a Bunch object (similar to a dictionary).
    Contains data (features) and target (class labels).

X = iris.data:

X represents the feature matrix.

It is a NumPy array of shape (150, 4) where each row corresponds to a sample and each column corresponds to a feature:

columns: Sepal length,Sepal width,Petal length,Petal width

y = iris.target:

y is a NumPy array of shape (150,) containing the class labels for each sample.

Class Labels are: 0: Setosa,1: Versicolor,2: Virginica

Split the Data set -> into Training and Test Sets:

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

train_test_split:

Splits the dataset into training and test sets.

Parameters:

X: Feature matrix.

y: Target vector.

test_size=0.2: 20% of the data is used for testing, and 80% is used for training.

random_state=42: Ensures reproducibility; the same split will occur every time you run the code.

Output Variables:

X_train: Training features (80% of data).

X_test: Test features (20% of data).

y_train: Training labels corresponding to X_train.

y_test: Test labels corresponding to X_test (not used in this script but typically used for evaluation).

Train a Random Forest Model: 

model = RandomForestClassifier()
model.fit(X_train, y_train)

RandomForestClassifier():

Initializes a Random Forest Classifier with default parameters.

Parameters:

n_estimators (default=100): Number of decision trees.

criterion (default="gini"): Function to measure the quality of a split.

max_depth, min_samples_split, min_samples_leaf: Control tree complexity to avoid overfitting.

model.fit(X_train, y_train):

Trains the Random Forest model on the training data.

During training:

Multiple decision trees are built using subsets of data and features.

The ensemble of trees “votes” on the final prediction for each sample.

Save the Trained Model to a File: 

with open("iris_model.pkl", "wb") as f:
    pickle.dump(model, f)

Saving the Model with pickle:

open("iris_model.pkl", "wb"):

Opens a file named iris_model.pkl in write-binary mode ("wb").




2. PART II FastAPI-based ML Model Deployment (app.py)

This FastAPI application -> web interface for users to input features of an Iris flower and get a prediction based on a trained Random Forest model. 
It provides HTML templates using Jinja2 and handles form submissions to make predictions.

Import Required Modules

from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import joblib
import numpy as np

FastAPI Components:

    FastAPI: Framework to create the API.
    Form: Used to extract form data from the request.
    Request: Represents the incoming HTTP request.
    HTMLResponse: Ensures responses are returned as HTML pages.
    StaticFiles: Serves static files like CSS, JavaScript and images.
    Jinja2Templates: Enables rendering of HTML templates.
    Machine Learning Libraries:
    joblib: Loads the trained ML model.
    numpy: Converts input data into a format suitable for model prediction.

Creating an instance of FastAPI:

app = FastAPI()

Configure Static Files and Templates:

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

    Mounts the static folder to serve CSS and JavaScript files.
    Defines the templates folder to store HTML files for rendering responses.

Load the Pre-trained ML Model:

model = joblib.load("iris_model.pkl")

    Loads the saved RandomForestClassifier model from iris_model.pkl.
    joblib.load() is used instead of pickle.load() for efficient deserialization.

Define Class Names for the Iris Dataset:

classes = ['Setosa', 'Versicolor', 'Virginica']

Maps numerical predictions (0, 1, 2) to actual Iris flower species.

Implement Home Route (GET /) - To Displays Input Form:

@app.get("/", response_class=HTMLResponse)
async def read_form(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

    Handles GET requests to / (homepage).
    Renders index.html, which contains a form for user input.
    The request object is passed to the template (required by Jinja2).

Implement  (POST /predict) - Handles Form Submission

@app.post("/predict", response_class=HTMLResponse)
async def predict(
    request: Request,
    sepal_length: float = Form(...),
    sepal_width: float = Form(...),
    petal_length: float = Form(...),
    petal_width: float = Form(...)
):

  
Convert Input Data for Model Prediction : Shape (1,4)

input_data = np.array([[sepal_length, sepal_width, petal_length, petal_width]])

Make Predictions:

prediction = model.predict(input_data)
probabilities = model.predict_proba(input_data)[0]

    model.predict() returns a class index (0, 1, or 2).
    model.predict_proba() returns the probability distribution for each class.

Map Prediction to Class Name:

predicted_class = classes[prediction[0]]

Format Prediction Probabilities:
Creates a dictionary mapping each class to its probability.
probability_dict = { classes[i]: round(prob, 2) for i, prob in enumerate(probabilities)}

Render Prediction Result in an HTML Template:

return templates.TemplateResponse(
    "result.html",
    {
        "request": request,
        "prediction": predicted_class,
        "probabilities": probability_dict,
    }
)

request-> is required by Jinja2.
prediction-> The predicted class name (e.g., "Setosa").
probabilities->The class probabilities { "Setosa": 0.85, "Versicolor": 0.10, "Virginica": 0.05 }.
Passes prediction data to result.html for display.
   

3. PART III HTML form- index.html

Your index.html file is a simple HTML form that allows users to input the Iris flower measurements and submit the data to the FastAPI backend for prediction.

4. Prediction Result- result.html
Shows the predicted Iris species inside


5. Running the App

    Ensure dependencies are installed

    $ pip install fastapi uvicorn numpy joblib scikit-learn jinja2

    Start the FastAPI server using Uvicorn

    $ uvicorn app:app --reload

    Open in Browser

    Go to http://127.0.0.1:8000/ to use the web form.

    open vscode > install thunder client to test the API
    or
    Interact with Swagger UI (API Docs)
    Open http://127.0.0.1:8000/docs to test the API.


Output:

![alt text](image.png)
![alt text](image-1.png)

Prediction Result:
![alt text](image-2.png)

