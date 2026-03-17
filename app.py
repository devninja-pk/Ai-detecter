from fastapi import FastAPI
from schema import User
import joblib
import pandas as pd

app = FastAPI()

try:
    model = joblib.load("ai_human_classifier_model.pkl")
    tf_vec = joblib.load("tfidf_vectorizer.pkl")
except Exception as e:
    print(f"Error loading model or vectorizer: {e}")


@app.get("/")
def root():
    return {"message": "Welcome to the AI vs Human Text Classifier API!"}

@app.post("/predict")
def pred(data: User):

    try:
        input_text = [data.text]

        vectorized = tf_vec.transform(input_text)

        prediction = model.predict(vectorized)
        result = prediction[0] 
        if result == 0:
            return {"prediction": "The text is likely ai-generated."}
        elif result == 1:
            return {"prediction": "The text is likely human-generated."}
        else:
            return {"prediction": "Written by AI or import by human."}
    except Exception as e:
        return {"error": str(e)}