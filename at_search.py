from typing import List, Tuple
import os
import joblib
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import linear_kernel
from at_db import all_records

VEC_PATH = './data/vectorizer.joblib'
MATRIX_PATH = './data/tfidf_matrix.joblib'

class SearchIndex:
    def __init__(self):
        self.vectorizer = None
        self.matrix = None
        self.corpus_codes = []

    def build(self):
        records = all_records()
        corpus = []
        self.corpus_codes = []
        for r in records:
            combined = ' '.join(filter(None, [
                str(r.get('naics_code','') or ''), str(r.get('naics_title','') or ''), str(r.get('naics_description','') or ''),
                str(r.get('index_entry','') or ''), str(r.get('segment_notes','') or ''), str(r.get('underwriting_notes','') or '')
            ]))
            corpus.append(combined)
            self.corpus_codes.append(r.get('naics_code'))
        if not corpus:
            self.vectorizer = None
            self.matrix = None
            return
        self.vectorizer = TfidfVectorizer(stop_words='english').fit(corpus)
        self.matrix = self.vectorizer.transform(corpus)
        os.makedirs('./data', exist_ok=True)
        joblib.dump(self.vectorizer, VEC_PATH)
        joblib.dump(self.matrix, MATRIX_PATH)

    def load(self):
        if os.path.exists(VEC_PATH) and os.path.exists(MATRIX_PATH):
            self.vectorizer = joblib.load(VEC_PATH)
            self.matrix = joblib.load(MATRIX_PATH)
            records = all_records()
            self.corpus_codes = [r.get('naics_code') for r in records]
        else:
            self.build()

    def query(self, text: str, top_n: int = 3) -> List[Tuple[str, float]]:
        if not self.vectorizer or not self.matrix:
            self.build()
            if not self.vectorizer:
                return []
        qv = self.vectorizer.transform([text])
        sims = linear_kernel(qv, self.matrix).flatten()
        if sims.sum() == 0:
            matches = [(code, 0.0) for code in self.corpus_codes if text.lower() in (code or '').lower()]
            return matches[:top_n]
        top_idx = sims.argsort()[::-1][:top_n]
        return [(self.corpus_codes[i], float(sims[i])) for i in top_idx]

_index = SearchIndex()

def load_index():
    _index.load()

def find_best_matches(text:str, top_n:int=3):
    return _index.query(text, top_n)
