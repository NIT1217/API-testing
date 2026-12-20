from fastapi  import FastAPI
from pydantic import BaseModel
import numpy as np

# from the module we are importing a object
from MLmodel import model

app=FastAPI()


class IrisFlower(BaseModel):
    SepalLengthCm:float
    SepalWidthCm: float
    PetalLengthCm: float
    PetalWidthCm:float
    
    
@app.post('/predict')
def predict(data:IrisFlower):
    #Ml model  expect the data in form of numpy array 
    #whereas pydantic convert into json
    feature= np.array([
        [ data.SepalLengthCm,
          data.SepalWidthCm,
          data.PetalLengthCm,
          data.PetalWidthCm]
    ])
    
    prediction = model.predict(feature)
    
    return {'prediction':prediction[0]}



    

