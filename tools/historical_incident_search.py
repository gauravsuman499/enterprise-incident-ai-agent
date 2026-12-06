from pathlib import Path


def search_historical_incidents(
    query: str,
):

    results = []

    incident_folder = Path(
        "data/incidents/historical"
    )

    print("Folder exists:", incident_folder.exists())

    for file in incident_folder.glob("*.txt"):

        print("Reading:", file)

        content = file.read_text()

        if query.lower() in content.lower():
            results.append(content)

    return results