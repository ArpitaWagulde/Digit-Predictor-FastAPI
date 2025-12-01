from fastapi import FastAPI, status, HTTPException, File, UploadFile
from pydantic import BaseModel
from src.predict import predict_data
from src.accuracy import get_model_accuracy
import io
from PIL import Image
import numpy as np

app = FastAPI()

class DigitsResponse(BaseModel):
    response:int

class AccuracyResponse(BaseModel):
    accuracy: float

@app.get("/", status_code=status.HTTP_200_OK)
async def health_ping():
    return {"status": "healthy"}

@app.post("/predict", response_model=DigitsResponse)
async def predict_digit(file: UploadFile = File(...)):
    try:
        # Read image into memory
        contents = await file.read()
        image = Image.open(io.BytesIO(contents)).convert("L")  # grayscale
        
        # Resize to match model input (e.g. 8x8 for sklearn digits)
        image = image.resize((8, 8))
        data = np.array(image).reshape(1, -1)

        prediction = predict_data(data)
        return DigitsResponse(response=int(prediction[0]))
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
    
@app.get("/accuracy", response_model=AccuracyResponse)
async def get_accuracy():
    try:
        accuracy = get_model_accuracy()
        return AccuracyResponse(accuracy=accuracy)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))