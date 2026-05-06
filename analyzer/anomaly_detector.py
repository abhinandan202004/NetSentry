import pandas as pd
from sklearn.ensemble import IsolationForest

def detect_anomalies(alerts):

    severity_map = {
        "INFO": 1,
        "WARNING": 2,
        "ERROR": 3,
        "CRITICAL": 4
    }

    values = []

    for alert in alerts:
        values.append([
            severity_map.get(alert["severity"], 1),
            alert["count"]
        ])

    df = pd.DataFrame(values, columns=["severity", "count"])

    model = IsolationForest(contamination=0.2, random_state=42)

    predictions = model.fit_predict(df)

    results = []

    for i, alert in enumerate(alerts):

        alert["anomaly"] = (
            "YES" if predictions[i] == -1 else "NO"
        )

        results.append(alert)

    return results