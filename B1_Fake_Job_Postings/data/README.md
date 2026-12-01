# Data — B1 Real or Fake Job Postings (EMSCAD)

The CSV is **not** committed. Place `fake_job_postings.csv` in this folder (`B1_Fake_Job_Postings/data/`).

## Option 1 — Kaggle (official source)

```bash
# needs a Kaggle API token in ~/.kaggle/kaggle.json
kaggle datasets download -d shivamb/real-or-fake-fake-jobposting-prediction --unzip -p B1_Fake_Job_Postings/data/
```

Page: https://www.kaggle.com/datasets/shivamb/real-or-fake-fake-jobposting-prediction

## Option 2 — Kaggle Notebook
Add Input → search "real-or-fake-fake-jobposting-prediction" and set `DATA_PATH` in the first code cell to
`/kaggle/input/real-or-fake-fake-jobposting-prediction/fake_job_postings.csv`.

## Integrity check (performed in the notebook)
The file used for the reported results has 17,880 rows × 18 columns, 866 fraudulent postings,
and MD5 `6cf8dba3fc88712d8d1181741874c041`. It was obtained from a public GitHub mirror of the
Kaggle file (`abbylmm/fake_job_posting/data/fake_job_postings.csv`) because Kaggle was not reachable from
the training machine; the row count, class counts and columns match the Kaggle description exactly.

## Citation
S. Bansal, "[Real or Fake] Fake JobPosting Prediction," Kaggle, 2020. Original corpus: Employment Scam Aegean
Dataset (EMSCAD), University of the Aegean, Laboratory of Information & Communication Systems Security —
S. Vidros, C. Kolias, G. Kambourakis, L. Akoglu, "Automatic Detection of Online Recruitment Frauds:
Characteristics, Methods, and a Public Dataset," *Future Internet* 9(1):6, 2017. Licence: CC0 (public domain).
