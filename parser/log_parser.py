import re
from parser.regex_rules import LOG_PATTERNS

def parse_logs(file_path):
    parsed_logs = []

    with open(file_path, "r") as file:
        logs = file.readlines()

    for log in logs:
        severity = "INFO"

        for key, pattern in LOG_PATTERNS.items():
            if re.search(pattern, log, re.IGNORECASE):

                if key in ["ERROR", "WARNING", "CRITICAL"]:
                    severity = key

                parsed_logs.append({
                    "log": log.strip(),
                    "type": key,
                    "severity": severity
                })

    return parsed_logs