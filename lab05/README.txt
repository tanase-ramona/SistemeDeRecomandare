Laborator 5: Recomandari content-based folosind cosine similarity
==================================================================

Dataset
-------
tesco_sample.json - produse de la supermarket-urile Tesco (fisierul sugerat in laborator).
Fiecare produs are un camp "description" cu text (si tag-uri HTML).
Unele produse apar de mai multe ori in fisier, asa ca am pastrat fiecare "sku" o singura data:
189 de produse unice.

Ce face scriptul (cosine_similarity_tesco.py)
---------------------------------------------
1. Citeste dataset-ul si elimina produsele duplicate.
2. Preproceseaza descrierile:
   - elimina tag-urile HTML si decodeaza entitatile (&amp; -> &);
   - transforma textul in litere mici;
   - elimina cifrele si caracterele speciale;
   - elimina stopwords in engleza (prin TfidfVectorizer).
3. Transforma descrierile in vectori TF-IDF (TfidfVectorizer, ca in tutorial).
4. Calculeaza matricea de cosine similarity intre toate produsele (189 x 189)
   si o salveaza in similarity_matrix.csv.
5. Afiseaza primele 10 perechi de produse cu cel mai mare scor.

Rulare
------
pip install pandas numpy scikit-learn
python cosine_similarity_tesco.py

Exemplu de produse asemanatoare
-------------------------------
Bondi Sands Aero Self Tanning Foam 225Ml  <->  Bondi Sands 1 Hour Express Foam 225Ml
Cosine similarity: 0.912

Perechea are sens: ambele sunt spume autobronzante Bondi Sands de 225 ml, cu descrieri
aproape identice (aerated self tanning foam, dual action formula, coconut scent,
aceleasi pasi de aplicare si avertismente). Urmatoarele cele mai apropiate produse
sunt tot autobronzante: Bondi Sands Liquid Gold Tan Oil (0.664) si
Skinny Tan Coconut Water Tanning Mist (0.440).

Alt exemplu: Dark Horse Merlot 75Cl are cel mai mare scor cu
Hardys Varietal Range Chardonnay 75Cl (0.345), adica tot un vin.

Observatie
----------
Unele perechi au scorul 1.000 (ex.: Tesco Numerical Candle 1 / Candle 3) deoarece
descrierile lor contin doar acelasi text generic ("Information", "Return to Tesco Stores Ltd.").
Similaritatea e corecta matematic, dar nu spune mare lucru despre produs, de aceea
am ales ca exemplu perechea Bondi Sands, care are descrieri bogate.
