# CortexLens

**Explainable Deep Learning for EEG-Based Motor Imagery Classification**

CortexLens is a research-oriented machine learning project that studies whether EEG recordings can distinguish **imagined left-fist movement** from **imagined right-fist movement**, and investigates which signal regions influence model predictions.

The project uses the original [PhysioNet EEG Motor Movement/Imagery Dataset (EEGMMIDB)](https://physionet.org/content/eegmmidb/1.0.0/). The implementation is developed from the original recordings; this repository does not redistribute the dataset.

> **Research prototype only.** CortexLens is not a medical device, diagnostic system, or validated real-time brain-computer interface.

## Research objectives

1. Acquire and inspect original EEG recordings and event annotations.
2. Build a reproducible preprocessing and epoching pipeline.
3. Compare classical ML baselines with neural models.
4. Evaluate both within-subject and subject-independent generalization.
5. Interpret model predictions with appropriate explainability methods.
6. Present signal, evaluation, and explanation results in an interactive dashboard.

## Dataset and task

- **Source:** PhysioNet EEGMMIDB, version 1.0.0.
- **Format:** EDF+ recordings with event annotations.
- **Sampling frequency:** 160 Hz.
- **Channels:** 64 EEG channels in the dataset.
- **Primary task runs:** 4, 8, and 12 (motor imagery).
- **Primary labels:** T1 = imagined left fist; T2 = imagined right fist.
- **Rest (T0):** excluded from the initial binary task; may be considered as a separately documented extension.

Always verify the event annotations and channel metadata from the actual files before epoch construction. Do not infer labels from file names alone.

## Planned modelling

| Track | Models / methods | Role |
|---|---|---|
| Classical ML | CSP + LDA, RBF-SVM | EEG-specific and nonlinear baselines |
| Feature baseline | Random Forest | Feature-based comparison |
| Deep learning | MLP | Dense neural baseline |
| Deep learning | EEGNet | Compact EEG-oriented CNN |
| Explainability | Integrated Gradients; channel/time ablation | Input-level interpretation |
| Explainability | SHAP, where appropriate | Feature-level interpretation |

Model selection and reporting will use the same subject-aware evaluation protocol wherever possible. No final performance figures are reported until experiments have actually been run.

## Evaluation principles

- Keep participants separated between training and test sets for cross-subject evaluation.
- Use grouped or subject-wise splits; never randomly split epochs in a way that leaks the same participant into both partitions.
- Fit normalization and learned preprocessing only on training data.
- Report accuracy, balanced accuracy, precision, recall, F1, ROC-AUC (when appropriate), Cohen's kappa, confusion matrices, and subject-level variability.
- Compare methods on identical splits and document any deviations.

## Repository structure

```text
CortexLens/
├── data/
│   └── README.md
├── pyproject.toml
├── src/
│   └── cortexlens/
│       ├── __init__.py
│       └── io.py
├── docs/
│   ├── methodology.md
│   └── team_plan.md
├── tests/
├── dashboard/
├── requirements.txt
├── .gitignore
└── README.md
```

## Quick start (Google Colab)

1. Open a new Google Colab notebook.
2. Clone this repository:

   ```bash
   !git clone https://github.com/boutsoniya/CortexLens.git
   %cd CortexLens
   ```

3. Install dependencies:

   ```bash
   !pip install -r requirements.txt
   ```

4. Open your working CortexLens experiment notebook in Google Colab. The active experiment notebook is currently maintained outside this repository; it has not yet been published in the GitHub tree.
5. Mount Google Drive if your processed dataset is stored there, then verify the dataset path and participant/run metadata before running cells.

Start with a small, explicit participant subset. Do not download all recordings until storage, runtime, and preprocessing have been checked. Before publishing results, add the notebook (without raw EEG data or private Drive paths) and the exact experiment configuration to this repository.

## Reproducibility

Record the participant IDs, run numbers, event mapping, filter settings, epoch window, random seed, split strategy, and package versions for every experiment. Keep raw and processed EEG files out of Git; use the instructions in `data/README.md`.

## References

- Schalk, G. et al. (2004). BCI2000: A General-Purpose Brain-Computer Interface (BCI) System. *IEEE Transactions on Biomedical Engineering*.
- PhysioNet: [EEG Motor Movement/Imagery Dataset](https://physionet.org/content/eegmmidb/1.0.0/).
- Lawhern, V. J. et al. (2018). EEGNet: A Compact Convolutional Network for EEG-based Brain-Computer Interfaces. *Journal of Neural Engineering*. https://doi.org/10.1088/1741-2552/aace8c

## Status

**Research implementation in progress.** The public repository currently documents the research question, methodology, evaluation safeguards, and package foundation. Active experiments are being developed in Google Colab, but the reproducible experiment notebook and final result artifacts have not yet been published in this GitHub repository. For that reason, this README does not present performance figures as final results. The next publication step is to add the notebook, configuration, split details, and verified subject-level results while keeping raw EEG recordings and processed data out of Git.
