from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from tensorflow.keras.models import load_model
from PIL import Image
import numpy as np
import io

# ✅ CREATE APP FI
app = FastAPI()

# ✅ ENABLE CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ✅ LOAD MODEL
model = load_model("plant_disease_model.keras")
@app.on_event("startup")
def show_model_info():
    print("MODEL OUTPUT SHAPE:", model.output_shape)
IMG_SIZE = 128

classes = [
    "Class 0", "Class 1", "Class 2", "Class 3",
    "Class 4", "Class 5", "Class 6", "Class 7",
    "Class 8", "Class 9", "Class 10", "Class 11",
    "Class 12"
]

def preprocess(image):
    image = image.resize((IMG_SIZE, IMG_SIZE))
    image = np.array(image) / 255.0
    image = np.expand_dims(image, axis=0)
    return image

@app.post("/predict")
async def predict(file: UploadFile = File(...)):
    try:
        print("\n\n======================")
        print("1️⃣ REQUEST RECEIVED")
        print("MODEL OUTPUT SHAPE:",model.output_shape)
        print("\n\n======================")

        contents = await file.read()
        print("2️⃣ FILE READ DONE")

        image = Image.open(io.BytesIO(contents)).convert("RGB")
        print("3️⃣ IMAGE OPENED")

        processed = preprocess(image)
        print("4️⃣ PREPROCESS DONE", processed.shape)

        prediction = model.predict(processed, verbose=0)
        print("5️⃣ MODEL PREDICTED", prediction)

        class_index = int(np.argmax(prediction))
        confidence = float(np.max(prediction))

        print("6️⃣ INDEX:", class_index, "CONF:", confidence)

        if class_index >= len(classes):
            disease_name = "Unknown"
        else:
            disease_name = classes[class_index]

        print("7️⃣ SUCCESS RESPONSE")

        return {
            "disease": disease_name,
            "confidence": confidence
        }

    except Exception as e:
        print("❌ ERROR:", str(e))
        return {
            "disease": str(e),
            "confidence": 0.0
        }