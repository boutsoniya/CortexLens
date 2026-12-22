# Dataset handling

## Source

Use the original PhysioNet EEG Motor Movement/Imagery Dataset (EEGMMIDB):

https://physionet.org/content/eegmmidb/1.0.0/

Do not use a GitHub mirror as the dataset source. Do not commit raw EDF recordings or generated subject data to this repository.

## Download approach

The project will use MNE-Python's EEGBCI dataset loader, which retrieves the original recordings from PhysioNet:

```python
from mne.datasets import eegbci

files = eegbci.load_data(
    subjects=[1],
    runs=[4, 8, 12],
    path="./data/raw",
    update_path=False,
)
```

Start with one participant and the motor-imagery runs. Confirm the downloaded file list and inspect annotations before scaling to more participants.

## Data conventions

- Preserve original EDF files unchanged.
- Store derived epochs/features under `data/processed/`.
- Keep participant IDs and run IDs in metadata.
- Document event mapping from the annotations in each experiment.
- Never mix participant data across train and test in a subject-independent evaluation.
- Do not upload recordings to GitHub.

## Dataset citation

PhysioNet, EEG Motor Movement/Imagery Dataset, version 1.0.0:
https://physionet.org/content/eegmmidb/1.0.0/
