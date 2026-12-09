from tools.runbook_reader import read_runbook


def main():

    runbook = read_runbook(
        "data/runbooks/authentication_timeout_runbook.txt"
    )

    print("\nRunbook Contents\n")
    print(runbook)


if __name__ == "__main__":
    main()