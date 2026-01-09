from config.config import Config
import joblib

class Pipeline:
    def __init__(self):
        self.model = joblib.load(Config.model_path)
        self.vectorizer = joblib.load(Config.vectorizer_path)

    def predict(self, text):
        result = self.model.predict(self.vectorizer.transform([text]))
        return "Spam" if result[0] == 1 else "Not Spam"