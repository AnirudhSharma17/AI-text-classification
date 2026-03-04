# Text Classification Notebook

This repository contains a Jupyter notebook `aitext.ipynb` that trains a Multinomial Naive Bayes text classifier using TF-IDF features.

Contents:
- `aitext.ipynb` — notebook with training, evaluation, and saving steps.
- `models/` — directory where trained artifacts are stored (created after running the notebook).

How to run:
1. Create a Python environment and install dependencies: `pip install -r requirements.txt`
2. Open `aitext.ipynb` in Jupyter or VS Code and run the cells in order.

Notes:
- The notebook saves `text_classification_model.joblib`, `tfidf_vectorizer.joblib`, `classification_report.csv`, and `confusion_matrix.png` into the `models/` folder.
- Add your dataset at `data.csv` or update the path in the notebook.

License: add a license if you plan to publish this repository publicly.
