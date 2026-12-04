# AI101-ML-Assignment-70172679

**AI-101 Introduction to Artificial Intelligence — Machine Learning Assignment: Three Data Modalities**
The University of Lahore, Department of Intelligent Systems · Instructor: Dr. Muhammad Awais · Fall 2026

| Name | Roll No. | Section |
|---|---|---|
| Haider Ali Babar | 70172679 | A |

## Graded tasks (one per pool)

| Pool | Task | Notebook | Report |
|---|---|---|---|
| A — Numerical | **A1** Breast Cancer Diagnosis | [A1_notebook.ipynb](A1_Breast_Cancer/A1_notebook.ipynb) | [70172679_A1_Report.pdf](A1_Breast_Cancer/report/70172679_A1_Report.pdf) |
| B — Numerical + Text | **B1** Fake Job Postings | [B1_notebook.ipynb](B1_Fake_Job_Postings/B1_notebook.ipynb) | [70172679_B1_Report.pdf](B1_Fake_Job_Postings/report/70172679_B1_Report.pdf) |
| C — Sequence-to-Sequence | **C3** Image Captioning | [C3_notebook.ipynb](C3_Image_Captioning/C3_notebook.ipynb) | [70172679_C3_Report.pdf](C3_Image_Captioning/report/70172679_C3_Report.pdf) |

Bonus tasks: none.

## Headline results (test set)

| Task | Selected model (chosen on CV / validation) | Test metrics |
|---|---|---|
| A1 | MLP (hidden 32, alpha = 1) | recall 0.952, precision 1.000, F1 0.976, ROC-AUC 0.997 |
| B1 | Linear SVM (C = 1, class-weighted), TF-IDF + structured | fraud F1 0.874, precision 0.908, recall 0.844, PR-AUC 0.931 |
| C3 | Soft-attention LSTM on EfficientNet-B0 grid, beam k = 5 | BLEU-1 0.631, BLEU-2 0.455, BLEU-3 0.322, BLEU-4 0.223 |

## Repository layout

```
AI101-ML-Assignment-70172679/
├── README.md               this file
├── AI_DISCLOSURE.md        AI-use statement for every task
├── requirements.txt        pinned package versions
├── .gitignore              data/, model weights, caches
├── A1_Breast_Cancer/
│   ├── A1_notebook.ipynb   executed, with outputs
│   ├── results.json        every reported number, written by the notebook
│   ├── figures/            all figures saved by the notebook
│   ├── report/             70172679_A1_Report.pdf + source/ (LaTeX + figures)
│   └── data/README.md      how to get the data
├── B1_Fake_Job_Postings/   same layout
└── C3_Image_Captioning/    same layout (+ prepare_captions.py)
```

## How to run

```bash
python3.11 -m venv venv && source venv/bin/activate
pip install -r requirements.txt
# 1. download the data for B1 and C3 as described in each task's data/README.md (A1 needs no download)
# 2. run a notebook top to bottom, from inside its task folder
cd A1_Breast_Cancer && jupyter nbconvert --to notebook --execute A1_notebook.ipynb --inplace
```

* Every notebook fixes `SEED = 42` (NumPy, scikit-learn, PyTorch) and writes `results.json`; the reports quote only
  numbers printed by the notebooks.
* The reported runs used Python 3.11.15 on a 2-core Intel Xeon CPU (no GPU). Run times: A1 ≈ 2 min, B1 ≈ 20 min
  (LightGBM grid dominates), C3 ≈ 95 min (feature caching 10 min, merge model 32 min, attention model 56 min, decoding ≈ 5 min; the CPU was shared with other jobs for part of this time).
* A1 and B1 are deterministic: re-running them reproduces the reported numbers exactly (verified). C3 is deterministic
  on the same CPU set-up; on a GPU (Colab/Kaggle) the PyTorch numbers can differ slightly from the reported ones.
* C3 on Colab/Kaggle: set Runtime → GPU; the notebook automatically uses CUDA when available.
* `QUICK=1 jupyter nbconvert ... C3_notebook.ipynb` runs C3 on a tiny subset as a smoke test (not used for reporting).

## Datasets (not committed)

* A1 — Breast Cancer Wisconsin (Diagnostic), UCI id 17 (bundled with scikit-learn).
* B1 — Real or Fake Job Postings (EMSCAD), Kaggle `shivamb/real-or-fake-fake-jobposting-prediction`.
* C3 — Flickr8k, Kaggle `adityajn105/flickr8k` (8,091 images × 5 captions).

See each `data/README.md` for download commands, integrity checks and citations.
