# Data — A1 Breast Cancer Wisconsin (Diagnostic)

Nothing needs to be downloaded. The dataset ships with scikit-learn and the notebook loads it with:

```python
from sklearn.datasets import load_breast_cancer
data = load_breast_cancer(as_frame=True)
```

- 569 samples × 30 real-valued features; target 0 = malignant (212), 1 = benign (357).
  The notebook re-codes the target so that **malignant = 1 (positive class)**.
- Original source: UCI Machine Learning Repository, dataset id 17 —
  https://archive.ics.uci.edu/dataset/17/breast+cancer+wisconsin+diagnostic
- Citation: W. Wolberg, O. Mangasarian, N. Street, W. Street, "Breast Cancer Wisconsin (Diagnostic)",
  UCI Machine Learning Repository, 1993. DOI: 10.24432/C5DW2B. Licence: CC BY 4.0.
