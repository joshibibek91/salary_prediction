from fastapi import FastAPI
import pickle
import pandas as pd

app = FastAPI()

# -------------------- Load Model --------------------
with open("model.pickle", "rb") as f:
    lr_model = pickle.load(f)





@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/salary")
def read_item(age: int, 
                    exp: int, 
                    bach: bool, 
                    master: bool, 
                    phd: bool):
    
    df = pd.DataFrame({
        "Age": [age],
        "Years of Experience": [exp],
        "Bachelor's": [1 if bach else 0],
        "Master's": [1 if master else 0],
        "PhD": [1 if phd else 0]
    })
    
    predicted_salary = lr_model.predict(df)[0]
    
    return {"predicted_salary": predicted_salary};