from collections import Counter

def suppress_duplicates(alerts):

    alert_messages = [alert["log"] for alert in alerts]

    counter = Counter(alert_messages)

    unique_alerts = []

    for alert in alerts:

        if alert["log"] not in [x["log"] for x in unique_alerts]:

            unique_alerts.append({
                "log": alert["log"],
                "severity": alert["severity"],
                "category": alert["category"],
                "count": counter[alert["log"]]
            })

    return unique_alerts