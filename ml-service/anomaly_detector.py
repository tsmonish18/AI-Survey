# anomaly_detector.py
from sklearn.ensemble import IsolationForest
import numpy as np
import re

def train_model():
    # [time, length, caps, dots, repeats]
    data = [
        [120, 300, 2, 0, 0],   # Normal
        [90, 250, 1, 0, 0],    # Normal
        [180, 400, 3, 0, 0],   # Normal
        [20, 50, 10, 3, 5],    # Anomalous
        [15, 40, 15, 5, 6],    # Anomalous
        [30, 60, 9, 4, 4],     # Anomalous
    ]
    model = IsolationForest(contamination=0.3, random_state=42)
    model.fit(data)
    return model

anomaly_model = train_model()

def is_anomalous(response):
    answers = response['answers']
    full_text = " ".join(str(val) for val in answers.values())

    time_taken = answers.get('time_taken_sec', 60)
    text_len = len(full_text)
    num_caps = sum(1 for c in full_text if c.isupper())
    num_dots = len(re.findall(r'\.{2,}', full_text))
    num_repeats = len(re.findall(r'\b(\w+)\s+\1\b', full_text, re.IGNORECASE))

    features = np.array([[time_taken, text_len, num_caps, num_dots, num_repeats]])
    pred = anomaly_model.predict(features)[0]
    score = anomaly_model.decision_function(features)[0]

    return pred == -1, float(score) < 0