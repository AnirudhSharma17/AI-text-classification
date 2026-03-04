from flask import Flask, render_template, request, jsonify
import joblib
from pathlib import Path
import logging

app = Flask(__name__, static_folder='static', template_folder='templates')

# Logging setup
logging.basicConfig(level=logging.INFO)

MODEL_PATH = Path('models') / 'text_classification_model.joblib'
VEC_PATH = Path('models') / 'tfidf_vectorizer.joblib'

model = joblib.load(MODEL_PATH) if MODEL_PATH.exists() else None
vectorizer = joblib.load(VEC_PATH) if VEC_PATH.exists() else None


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    if model is None or vectorizer is None:
        return jsonify({
            'error': 'Model or vectorizer not found. Please train and move artifacts to models/.'
        }), 500

    try:
        data = request.get_json()
        text = data.get('text', '').strip()

        if not text:
            return jsonify({'error': 'Please enter some text.'}), 400

        X = vectorizer.transform([text])
        prediction = model.predict(X)[0]

        confidence = None
        if hasattr(model, 'predict_proba'):
            proba = model.predict_proba(X)[0]
            confidence = round(float(max(proba)) * 100, 2)

        return jsonify({
            'prediction': str(prediction),
            'confidence': confidence
        })

    except Exception as e:
        logging.error(f"Prediction error: {str(e)}")
        return jsonify({'error': 'Something went wrong during prediction.'}), 500


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)