# src/nlp_reports.py
# Simple TF-IDF + logistic regression pipeline for demoing patrol report classification
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import joblib

class SimpleReportClassifier:
    def __init__(self):
        self.vec = TfidfVectorizer(max_features=2000)
        self.clf = LogisticRegression(max_iter=500)

    def fit(self, texts, labels):
        X = self.vec.fit_transform(texts)
        self.clf.fit(X, labels)

    def predict(self, texts):
        X = self.vec.transform(texts)
        return self.clf.predict(X)

    def save(self, path):
        joblib.dump({'vec': self.vec, 'clf': self.clf}, path)

    def load(self, path):
        obj = joblib.load(path)
        self.vec = obj['vec']
        self.clf = obj['clf']
