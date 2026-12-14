import pandas as pd
import numpy as np
import json
from pathlib import Path

project_path = Path(__file__).resolve().parents[1]

# Load preprocessed training dataset

train = pd.read_csv(
    project_path / "data" / "ml_train_processed.csv"
)

features = [
    "historical_payments",
    "historical_late_pct",
    "historical_unpaid_pct"
]

X = train[features].to_numpy(dtype=float)

y = train["missed_payment_target"].to_numpy(
    dtype=float
)

# Initialise model parameters

weights = np.zeros(X.shape[1])

bias = np.log(y.mean() / (1 - y.mean()))

learning_rate = 0.05
iterations = 5000
regularisation = 0.01

# Sigmoid function

def sigmoid(z):
    z = np.clip(z, -500, 500)
    return 1 / (1 + np.exp(-z))

# Binary cross-entropy loss

def calculate_loss(y, probabilities, weights):

    probabilities = np.clip(
        probabilities, 1e-10, 1 - 1e-10
    )

    loss = -np.mean(
        y * np.log(probabilities)
        + (1 - y) * np.log(1 - probabilities)
    )

    penalty = (
        regularisation / 2
    ) * np.sum(weights ** 2)

    return loss + penalty

# Record initial loss

initial_predictions = sigmoid(X @ weights + bias)

initial_loss = calculate_loss(
    y, initial_predictions, weights
)

loss_history = []

# Train logistic regression

for iteration in range(iterations):

    probabilities = sigmoid(X @ weights + bias)

    errors = probabilities - y

    dw = (
        X.T @ errors / len(y)
        + regularisation * weights
    )

    db = errors.mean()

    weights -= learning_rate * dw
    bias -= learning_rate * db

    if iteration % 100 == 0:

        loss = calculate_loss(
            y,
            sigmoid(X @ weights + bias),
            weights
        )

        loss_history.append({
            "iteration": iteration + 1,
            "loss": float(loss)
        })

# Calculate final training loss

final_predictions = sigmoid(X @ weights + bias)

final_loss = calculate_loss(
    y, final_predictions, weights
)

loss_history.append({
    "iteration": iterations,
    "loss": float(final_loss)
})

# Validate training

assert np.isfinite(weights).all()
assert np.isfinite(bias)
assert final_loss <= initial_loss

# Save trained model

model = {
    "model_type": "Logistic Regression",
    "implementation": "NumPy Gradient Descent",
    "features": features,
    "weights": weights.tolist(),
    "bias": float(bias),
    "learning_rate": learning_rate,
    "iterations": iterations,
    "regularisation": regularisation,
    "training_records": len(train),
    "initial_loss": float(initial_loss),
    "final_loss": float(final_loss),
    "target": "missed_payment_target",
    "prediction_horizon": "Three Months"
}

with open(
    project_path / "models" /
    "logistic_regression_model.json",
    "w"
) as file:
    json.dump(model, file, indent=4)

# Export training history

pd.DataFrame(loss_history).to_csv(
    project_path / "outputs" /
    "model_training_history.csv",
    index=False
)

# Export model coefficients

coefficients = pd.DataFrame({
    "feature": features,
    "coefficient": weights,
    "odds_ratio": np.exp(weights)
})

coefficients.to_csv(
    project_path / "outputs" /
    "model_coefficients.csv",
    index=False
)

# Display results

print("PRIVATE CREDIT - LOGISTIC REGRESSION")
print("----------------------------------------")

print("Training Records:", len(train))
print("Model Features:", len(features))
print("Training Iterations:", iterations)

print(f"Initial Loss: {initial_loss:.6f}")
print(f"Final Loss: {final_loss:.6f}")

print("----------------------------------------")
print("MODEL COEFFICIENTS")

print(coefficients.round(6).to_string(index=False))

print("----------------------------------------")
print("MODEL TRAINING COMPLETED")
print("MODEL SAVED SUCCESSFULLY")