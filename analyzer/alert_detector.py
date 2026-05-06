def categorize_alert(log):

    log = log.lower()

    if "packet loss" in log:
        return "Connectivity Issue"

    elif "authentication" in log:
        return "Authentication Failure"

    elif "cpu" in log:
        return "CPU Issue"

    elif "memory" in log:
        return "Memory Issue"

    elif "timeout" in log:
        return "Service Timeout"

    else:
        return "Unknown"


def process_alerts(parsed_logs):

    processed = []

    for entry in parsed_logs:

        category = categorize_alert(entry["log"])

        processed.append({
            "log": entry["log"],
            "severity": entry["severity"],
            "category": category
        })

    return processed