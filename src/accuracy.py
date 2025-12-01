import joblib
from src.data import load_data, split_data
from sklearn.metrics import accuracy_score
import os

def get_model_accuracy():
    """
    Calculate the accuracy of the trained model on the test data.
    Returns:
        accuracy (float): Accuracy of the model on the test set.
    """
    X, y = load_data()
    _, X_test, _, y_test = split_data(X, y)
    model_path = os.path.join("model", "digits_model.pkl")
    if os.path.exists(model_path):
        model = joblib.load(model_path)
    else:
        model = joblib.load("../model/digits_model.pkl")
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    return accuracy