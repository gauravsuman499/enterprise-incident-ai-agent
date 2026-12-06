def read_runbook(file_path: str) -> str:
    """
    Read runbook contents from a file.
    """

    with open(file_path, "r") as file:
        return file.read()