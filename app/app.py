from fastapi import FastAPI, Form, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import joblib
import numpy as np


# FastAPI: Framework to create the API.
# Form: Used to extract form data from the request.
# Request: Represents the incoming HTTP request.
# HTMLResponse: Ensures responses are returned as HTML pages.
# StaticFiles: Serves static files like CSS, JavaScript and images.
# Jinja2Templates: Enables rendering of HTML templates.

# joblib: Loads the trained ML model.
# numpy: Converts input data into a format suitable for model prediction.

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")




classes = ['Setosa', 'Versicolor', 'Virginica']

def model_view_selection(request,form_data):
    if request.method == 'POST':
        
        if form_data.get('radio-1')=='1':
            print(form_data.get('radio-1'))
            model = joblib.load("iris_model_random.pkl")

        elif form_data.get('radio-1')=='2':
            print(form_data.get('radio-1'))
            model = joblib.load("iris_model_logestic.pkl")
        else:
            # Default model Random Forest
            model = joblib.load("iris_model_logestic.pkl")
        return model
    

@app.get("/", response_class=HTMLResponse)
async def read_form(request: Request):
   
    return templates.TemplateResponse("index.html", {"request": request})

@app.post("/predict", response_class=HTMLResponse)
async def predict(
    request: Request,
    sepal_length: float = Form(...),
    sepal_width: float = Form(...),
    petal_length: float = Form(...),
    petal_width: float = Form(...)
):
    form_data = await request.form()
    model_p = model_view_selection(request,form_data)
    input_data = np.array([[sepal_length, sepal_width, petal_length, petal_width]])
    prediction = model_p.predict(input_data)
    probabilities = model_p.predict_proba(input_data)[0]
    predicted_class = classes[prediction[0]]
    probability_dict = {classes[i]: round(prob, 2) for i, prob in enumerate(probabilities)}

    # Passes prediction data to result.html for display.
    # request is required by Jinja2.
    # prediction: The predicted class name (e.g., "Setosa").
    # probabilities: The class probabilities { "Setosa": 0.85, "Versicolor": 0.10, "Virginica": 0.05 }.
    return templates.TemplateResponse( "result.html", { "request": request, "prediction": predicted_class, "probabilities": probability_dict, } )
