from time import time


class WorkflowMetrics:

    def __init__(self):

        self.start_time = None

    def start(self):

        self.start_time = time()

    def stop(self):

        duration = (
            time()
            - self.start_time
        )

        print(
            f"\n[METRIC] "
            f"Workflow Duration: "
            f"{duration:.2f} seconds"
        )