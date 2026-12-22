# Research methodology

## Research question

How accurately can machine-learning models distinguish imagined left-fist and right-fist movement from EEG, and how can their predictions be interpreted?

## Scope

The first deliverable is a binary motor-imagery classification task:
- T1: imagined left fist
- T2: imagined right fist
- Runs 4, 8, and 12

Rest (T0) is not part of the initial binary task. Any later three-class extension must be treated as a separate experiment.

## Pipeline

1. Acquire original EDF+ files from PhysioNet.
2. Inspect channel names, sampling frequency, annotations, and recording quality.
3. Select EEG channels and define an explicit event-to-label mapping.
4. Apply a documented band-pass filter. Start with a conventional motor-imagery range and justify the final choice.
5. Extract epochs relative to annotated events, with a documented time window and baseline policy.
6. Inspect bad channels, artifacts, class balance, and epoch counts.
7. Build classical baselines (CSP + LDA and RBF-SVM).
8. Build neural baselines (MLP and EEGNet).
9. Evaluate on fixed, subject-aware splits.
10. Explain predictions and test explanation stability with ablations.

## Evaluation

### Within-subject

For each participant, split trials into training and test sets without allowing an epoch to appear in both. Report participant-level results and their distribution.

### Subject-independent

Hold out entire participants for testing. Use grouped splits so a participant cannot occur in both training and test partitions. Keep a validation group separate from the final test group where feasible.

### Leakage controls

- Fit scalers, feature selection, CSP, and other learned transforms on training data only.
- Apply fitted transforms to validation/test data without refitting.
- Do not select hyperparameters using the final test set.
- Keep all epochs from a trial in one partition.
- Report the split seed and participant IDs.

### Metrics

Report accuracy, balanced accuracy, precision, recall, F1, confusion matrix, and Cohen's kappa. Add ROC-AUC only when the evaluation setup and score outputs make it appropriate. Include per-subject results and variability, not only a pooled score.

## Explainability

Use Integrated Gradients for differentiable neural models where the input and baseline are defined carefully. Investigate channel and time relevance, then test whether conclusions are stable across examples and participants.

Use channel/time ablations as a sanity check. SHAP can be used for feature-based models if the feature representation is clearly defined and computational cost is manageable.

An explanation is evidence about model behaviour, not proof of a biological mechanism. Avoid clinical claims.

## Reproducibility record

For each run, record:
- dataset version and participant/run IDs
- event mapping and epoch window
- filter settings and channel selection
- preprocessing and normalization details
- model configuration and random seed
- train/validation/test participant IDs
- metrics and software versions
