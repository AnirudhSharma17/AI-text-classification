Frontend usage

Run the Flask app locally to serve a simple UI for classifying text.

1. Install dependencies:

```
pip install -r requirements.txt
```

2. Ensure trained artifacts are in `models/`: `text_classification_model.joblib` and `tfidf_vectorizer.joblib`.

3. Start the app:

```
python -m app.app
```

4. Open http://localhost:5000 in your browser.
