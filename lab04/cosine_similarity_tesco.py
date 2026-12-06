import html
import json
import re

import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Dataset: produse Tesco, fiecare cu un camp "description" (text + tag-uri HTML)
PATH_DATASET = 'tesco_sample.json'


def preprocess(text):
    """Pipeline de preprocesare (ca in tutorial)"""
    text = re.sub(r'<[^>]+>', ' ', text)        # 1. eliminare tag-uri HTML
    text = html.unescape(text)                  # &amp; -> &, &lt; -> <, etc.
    text = text.lower()                         # 2. litere mici
    text = re.sub(r'[^a-z\s]', ' ', text)       # 3. eliminare cifre si caractere speciale
    return re.sub(r'\s+', ' ', text).strip()


# Citire dataset
with open(PATH_DATASET, encoding='utf-8') as f:
    df = pd.DataFrame(json.load(f))

# Unele produse apar de mai multe ori in fisier -> pastram o singura data fiecare sku
df = df.drop_duplicates(subset='sku').reset_index(drop=True)
print(f"Produse unice: {len(df)}")

documents = df['description'].apply(preprocess)

# Transformare texte in vectori TF-IDF (stopwords in engleza eliminate de vectorizer)
tfidf = TfidfVectorizer(stop_words='english')
response = tfidf.fit_transform(documents)
print(f"Dimensiune vocabular: {len(tfidf.vocabulary_)}")

# Matricea de scoruri cosine similarity (N x N)
similarity = cosine_similarity(response)
print("\nMatricea de similaritate (primele 5x5):")
print(np.round(similarity[:5, :5], 3))

# Salvam matricea completa, cu numele produselor pe linii si coloane
pd.DataFrame(similarity, index=df['name'], columns=df['name']).round(4) \
    .to_csv('similarity_matrix.csv', encoding='utf-8')
print("\nMatricea completa a fost salvata in similarity_matrix.csv")

# Cele mai asemanatoare perechi de produse (fara diagonala, fiecare pereche o data)
i, j = np.triu_indices(len(df), k=1)
top = np.argsort(similarity[i, j])[::-1][:10]
print("\nTop 10 perechi de produse asemanatoare:")
for k in top:
    a, b = i[k], j[k]
    print(f"{similarity[a, b]:.3f}  {df['name'][a]}  <->  {df['name'][b]}")
