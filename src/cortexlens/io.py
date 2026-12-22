"""Dataset acquisition helpers for the PhysioNet EEGMMIDB dataset."""

from pathlib import Path
from collections.abc import Sequence

from mne.datasets import eegbci

DEFAULT_RUNS = (4, 8, 12)


def download_subject(
    subject: int,
    data_dir: str | Path = "data/raw",
    runs: Sequence[int] = DEFAULT_RUNS,
) -> list[str]:
    """Download selected EEGBCI runs for one subject from PhysioNet.

    Parameters
    ----------
    subject:
        PhysioNet subject number (1-based).
    data_dir:
        Local directory for original EDF recordings. Keep this directory
        out of version control.
    runs:
        EEGBCI run numbers. The default selects motor-imagery runs.

    Returns
    -------
    list[str]
        Paths returned by MNE's EEGBCI loader.
    """
    if not isinstance(subject, int) or subject < 1:
        raise ValueError("subject must be a positive integer")

    selected_runs = tuple(int(run) for run in runs)
    if not selected_runs:
        raise ValueError("runs must contain at least one run")
    if any(run < 1 for run in selected_runs):
        raise ValueError("run numbers must be positive")

    destination = Path(data_dir)
    destination.mkdir(parents=True, exist_ok=True)

    files = eegbci.load_data(
        subjects=[subject],
        runs=list(selected_runs),
        path=str(destination),
        update_path=False,
    )
    return [str(Path(file)) for file in files]
