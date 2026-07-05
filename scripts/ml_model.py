import pandas as pd
import joblib

from sklearn.model_selection import train_test_split

from sklearn.linear_model import LogisticRegression

from sklearn.metrics import accuracy_score


def train_model():

    data = pd.read_csv("data/dataset/candidate_scores.csv")

    X = data[["SimilarityScore"]]

    y = data["Selected"]

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=42
    )

    model = LogisticRegression()

    model.fit(X_train, y_train)
    import os
    os.makedirs("models", exist_ok=True)
    joblib.dump(model, "models/resume_ranking_model.pkl")

    predictions = model.predict(X_test)

    accuracy = accuracy_score(y_test, predictions)

    return model, accuracy