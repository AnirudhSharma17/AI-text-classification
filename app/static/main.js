document.getElementById('predictBtn').addEventListener('click', async () => {
  const text = document.getElementById('inputText').value;
  const resDiv = document.getElementById('result');
  resDiv.textContent = 'Predicting...';
  try {
    const resp = await fetch('/predict', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ text })
    });
    const data = await resp.json();
    if (resp.ok) {
      resDiv.innerHTML = `<strong>Prediction:</strong> ${data.prediction}` + (data.probabilities ? `<pre>${JSON.stringify(data.probabilities, null, 2)}</pre>` : '');
    } else {
      resDiv.textContent = data.error || 'Prediction error';
    }
  } catch (err) {
    resDiv.textContent = 'Request failed: ' + err;
  }
});
