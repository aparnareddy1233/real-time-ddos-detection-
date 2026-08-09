from flask import Flask, render_template
import pandas as pd
import numpy as np
import glob
from tensorflow.keras.models import load_model
from sklearn.preprocessing import MinMaxScaler

app = Flask(__name__)

# ===============================
# Load trained model
# ===============================
model = load_model("model.h5")

# ===============================
# Load parquet data
# ===============================
files = glob.glob("parquet_data/*.parquet")
df_list = [pd.read_parquet(f) for f in files]
data = pd.concat(df_list, ignore_index=True)

# Detect label column
label_col = None
for col in data.columns:
    if "label" in col.lower():
        label_col = col
        break

# Convert labels to binary
data[label_col] = data[label_col].apply(
    lambda x: 0 if str(x).lower() == "benign" else 1
)

# Prepare features
X = data.drop(label_col, axis=1)
X = X.select_dtypes(include=[np.number])
X.replace([np.inf, -np.inf], np.nan, inplace=True)
X.fillna(0, inplace=True)

scaler = MinMaxScaler()
X = scaler.fit_transform(X)
X = X.reshape((X.shape[0], 1, X.shape[1]))

# ===============================
# Severity function
# ===============================
def get_severity(prob):
    if prob < 0.4:
        return "LOW"
    elif prob < 0.7:
        return "MEDIUM"
    else:
        return "HIGH"

# ===============================
# Route
# ===============================
@app.route("/")
def index():
    probs = []
    sevs = []

    # Generate data for graphs
    for _ in range(20):
        idx = np.random.randint(0, len(X))
        sample = X[idx]
        pred = model.predict(sample.reshape(1,1,X.shape[2]), verbose=0)
        prob = float(pred[0][0])
        probs.append(round(prob, 2))

        if prob > 0.5:
            sevs.append(get_severity(prob))
        else:
            sevs.append("NONE")

    # Main display (last value)
    probability = probs[-1]
    severity = sevs[-1]

    if probability > 0.5:
        result = "DDoS ATTACK"
    else:
        result = "NORMAL TRAFFIC"
        severity = "NONE"

    return render_template(
        "index.html",
        result=result,
        severity=severity,
        probability=probability,
        probs=probs,
        sevs=sevs
    )

if __name__ == "__main__":
    app.run(debug=True)
