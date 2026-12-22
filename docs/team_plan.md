# Team implementation plan

The project is planned for a 2–4 week academic deadline. Assign one owner per workstream; teammates should review one another's outputs and use the same data/split conventions.

## Workstreams

| Workstream | Responsibilities | Deliverable |
|---|---|---|
| Data and signal processing | PhysioNet download, EDF inspection, event mapping, filtering, epoching, quality checks | Reusable preprocessing pipeline and data report |
| Classical ML | CSP + LDA, SVM, feature baselines, subject-aware evaluation | Baseline results and confusion matrices |
| Deep learning | MLP and EEGNet training, regularization, reproducible experiments | Model checkpoints/configs and comparison |
| Explainability and integration | Integrated Gradients, ablations, dashboard, documentation and demo | Explanation figures and working demo |

For a smaller team, combine explainability with deep learning, and combine dashboard integration with classical ML. One person should own final integration and ensure that all results use the same evaluation protocol.

## Week 1 — foundations

- Confirm dataset access and event annotations.
- Download a small participant subset in Colab.
- Build EDF inspection and preprocessing.
- Validate class counts and epoch shapes.
- Agree on participant-wise splits and experiment logging.

**Exit criterion:** a reproducible dataset-to-epoch pipeline on a small subset.

## Week 2 — baselines and neural model

- Implement CSP + LDA and SVM baselines.
- Implement MLP and EEGNet.
- Train on a manageable subset in Colab.
- Save configurations, metrics, and confusion matrices.

**Exit criterion:** at least one valid classical baseline and one valid neural model using the same documented split.

## Week 3 — explainability and generalization

- Run subject-independent evaluation.
- Add Integrated Gradients or a suitable model explanation.
- Perform channel/time ablations.
- Check whether conclusions are stable across held-out participants.

**Exit criterion:** interpretable results with documented limitations and no subject leakage.

## Week 4 — integration and submission

- Build a lightweight Streamlit dashboard or notebook-based demo.
- Finalize README, methodology, diagrams, and result tables.
- Re-run key experiments from a clean Colab runtime.
- Prepare presentation and viva answers.

**If the deadline is closer to two weeks:** prioritize one clean binary task, CSP + LDA, EEGNet, subject-aware evaluation, one explanation method, and a notebook demo. Treat the dashboard and optional model variants as stretch goals.

## Team workflow

- Use feature branches and pull requests for substantive work.
- Keep raw EEG files, model checkpoints, and secrets out of Git.
- Agree on function signatures and data shapes before parallel implementation.
- Do not report placeholder or unrun metrics as results.
- Integrate in small, reviewable batches and run the same tests before merging.
