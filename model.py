from sklearn.linear_model import LogisticRegression
import numpy as np
import joblib

# Example data (order total vs priority)
X = np.array([[50], [100], [200], [500]])
y = np.array([0, 0, 1, 1])  # 0=low, 1=high priority

model = LogisticRegression()
model.fit(X, y)

joblib.dump(model, "model.pkl")

print("Model trained!")