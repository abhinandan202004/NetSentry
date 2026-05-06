import pandas as pd

def generate_report(alerts, output_file="alert_report.csv"):

    df = pd.DataFrame(alerts)

    df.to_csv(output_file, index=False)

    print(f"Report generated: {output_file}")