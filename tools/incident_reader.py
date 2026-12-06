def read_incident(file_path: str) -> str:
    """
    Read incident details from a file.
    """

    with open(file_path, "r") as file:
        return file.read()