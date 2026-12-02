from datetime import datetime


def trace_step(
    step_name: str,
):

    print(
        f"\n[TRACE] "
        f"{datetime.now().strftime('%H:%M:%S')} "
        f"| {step_name}"
    )