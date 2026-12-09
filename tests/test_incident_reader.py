from tools.incident_reader import read_incident


def main():

    incident = read_incident(
        "data/incidents/incident_1001.txt"
    )

    print("\nIncident Details\n")
    print(incident)


if __name__ == "__main__":
    main()