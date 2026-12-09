def read_metrics(metrics_file_path: str) -> list[str]:
    """
    Read metrics file and return observations.
    """

    findings = []

    with open(metrics_file_path, "r") as file:
        lines = file.readlines()

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if "Current:" in line:
            findings.append(line)

    return findings