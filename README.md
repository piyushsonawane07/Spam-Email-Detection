## Spam Email Detection

Minimal project to classify email text as **Spam** or **Not Spam** using a pre-trained model and vectorizer saved in `artifacts/model/`.

### Setup
- Python 3.13+
- Install deps: `pip install -e .`
- Ensure artifacts exist at:
  - `artifacts/model/sed_model.pkl`
  - `artifacts/model/sed_vectorizer.pkl`
  (paths are configured in `config/config.py`)

### CLI usage
The CLI uses `argparse` and lives in `main.py`.

Classify text via argument:
```
python main.py --text "You won $1,000,000! Click now"
```

Or read from stdin (supports multiline):
```
python main.py
<paste email body>
Ctrl-D  # Ctrl-Z on Windows
```

### Streamlit UI
An interactive UI is available in `app.py`.
```
streamlit run app.py
```
Then open the provided local URL and paste email text to classify.

### Notes
- If artifacts are missing or paths change, update `config/config.py`.
- Models are loaded once per run; predictions call `Pipeline.predict`.
