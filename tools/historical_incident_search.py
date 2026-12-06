from pathlib import Path


def load_historical_incidents():

    incidents = []

    incident_folder = Path(
        "data/incidents/historical"
    )

    print(
        "Folder exists:",
        incident_folder.exists()
    )

    for file in incident_folder.glob(
        "*.txt"
    ):

        print(
            "Reading:",
            file
        )

        content = file.read_text()

        incidents.append(
            content
        )

    return incidents