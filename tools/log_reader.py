from pathlib import Path


def read_logs(log_file_path: str) -> list[str]:
    """
    Read log file and extract important findings.
    """

    findings = []

    with open(log_file_path, "r") as file:
        log_content = file.readlines()

    for line in log_content:

        if "ERROR" in line:
            findings.append(line.strip())

    return findings