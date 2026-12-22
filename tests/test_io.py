import pytest

from cortexlens.io import download_subject


def test_download_subject_rejects_non_positive_subject():
    with pytest.raises(ValueError, match="positive integer"):
        download_subject(0)


def test_download_subject_rejects_empty_runs():
    with pytest.raises(ValueError, match="at least one run"):
        download_subject(1, runs=[])


def test_download_subject_rejects_non_positive_run():
    with pytest.raises(ValueError, match="positive"):
        download_subject(1, runs=[0])
