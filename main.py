from parser.log_parser import parse_logs

from analyzer.alert_detector import process_alerts

from analyzer.duplicate_handler import suppress_duplicates

from analyzer.anomaly_detector import detect_anomalies

from reports.report_generator import generate_report

from database.db_handler import create_table, insert_alert


def main():

    print("Parsing logs...")

    parsed_logs = parse_logs("logs/sample.log")

    print("Processing alerts...")

    processed_alerts = process_alerts(parsed_logs)

    print("Suppressing duplicates...")

    unique_alerts = suppress_duplicates(processed_alerts)

    print("Detecting anomalies...")

    final_alerts = detect_anomalies(unique_alerts)

    print("Saving alerts to database...")

    create_table()

    for alert in final_alerts:
        insert_alert(alert)

    print("Generating report...")

    generate_report(final_alerts)

    print("Completed Successfully")


if __name__ == "__main__":
    main()