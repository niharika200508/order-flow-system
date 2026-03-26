import joblib

model = joblib.load("model.pkl")

def predict_order(total):
    return int(model.predict([[total]])[0])