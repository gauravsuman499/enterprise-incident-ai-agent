from tools.metrics_reader import read_metrics


def main():

    findings = read_metrics(
        "data/metrics/authentication_metrics.txt"
    )

    print("\nMetric Findings\n")

    for finding in findings:
        print(finding)


if __name__ == "__main__":
    main()