from tools.log_reader import read_logs


def main():

    findings = read_logs(
        "data/logs/authentication_service.log"
    )

    print("\nLog Findings\n")

    for finding in findings:
        print(finding)


if __name__ == "__main__":
    main()