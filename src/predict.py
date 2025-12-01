import joblib
import os

def predict_data(X):
    """
    Predict the class labels for the input data.
    Args:
        X (numpy.ndarray): Input data for which predictions are to be made.
    Returns:
        y_pred (numpy.ndarray): Predicted class labels.
    """
    model_path = os.path.join("model", "digits_model.pkl")
    if os.path.exists(model_path):
        model = joblib.load(model_path)
    else:
        model = joblib.load("../model/digits_model.pkl")
    y_pred = model.predict(X)
    return y_pred
