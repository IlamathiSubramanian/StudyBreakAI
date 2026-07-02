import pandas as pd
import pickle
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score, confusion_matrix

def train():
    
    try:
        df = pd.read_csv("studybreak.csv")
    except FileNotFoundError:
        print("Error: studybreak.csv not found! Run generate_dataset.py first.")
        return
    
    
    X = df[["Study_Hours", "Concentration", "Fatigue"]]
    y = df["Take_Break"]
    
    
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    
    
    model = DecisionTreeClassifier(max_depth=3, random_state=42)
    model.fit(X_train, y_train)
    
    
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    cm = confusion_matrix(y_test, y_pred)
    
    print(f"Model Accuracy: {accuracy * 100:.1f}%")
    print("Confusion Matrix:")
    print(cm)
    
    
    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)
    print("Saved model.pkl")

if __name__ == "__main__":
    train()
