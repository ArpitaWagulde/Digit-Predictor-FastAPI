from sklearn.neighbors import KNeighborsClassifier
import joblib
from src.data import load_data, split_data
import os

def fit_model(X_train, y_train):
    """
    Train a Classifier and save the model to a file.
    Args:
        X_train (numpy.ndarray): Training features.
        y_train (numpy.ndarray): Training target values.
    """
    dt_classifier = KNeighborsClassifier(n_neighbors=5)
    dt_classifier.fit(X_train, y_train)
    if os.path.exists("model"):
        joblib.dump(dt_classifier, os.path.join("model", "digits_model.pkl"))
    else:
        joblib.dump(dt_classifier, "../model/digits_model.pkl")

if __name__ == "__main__":
    X, y = load_data()
    X_train, _, y_train, _ = split_data(X, y)
    fit_model(X_train, y_train)
