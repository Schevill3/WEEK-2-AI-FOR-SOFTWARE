# src/predict.py
import numpy as np
from tensorflow.keras.models import load_model

def predict_image(model, img_array):
    # img_array: preprocessed (H,W,3) float32 scaled 0-1 or 0-255
    x = img_array.astype('float32')
    x = x / 255.0
    x = np.expand_dims(x, axis=0)
    preds = model.predict(x)
    return preds
