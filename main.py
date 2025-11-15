from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Hello Swati! Your API is working 🎉"}

@app.get("/predict")
def predict(age: int, salary: int):
    score = age * 2 + salary * 0.1
    return {"prediction_score": score}