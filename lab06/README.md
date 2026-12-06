# Laborator 6: Recombee - interacțiuni și recomandări

Continuarea [Laboratorului 3](../lab03/): peste catalogul de cărți deja încărcat în Recombee se adaugă utilizatori și interacțiuni de tip vizualizare (`AddDetailView`), apoi se cer recomandări cu `RecommendItemsToUser`.

## Dataset

- **Fișier:** [`books.csv`](books.csv), același dataset ca la Laboratoarele 2 și 3 ([Kaggle – 7k Books with Metadata](https://www.kaggle.com/datasets/dylanjcastillo/7k-books-with-metadata))
- **ID item:** coloana `isbn13`, aceeași folosită ca `itemId` la Laboratorul 3. Interacțiunile se fac doar cu ID-uri existente în catalog.

## Utilizatori și interacțiuni

Scriptul [`recombee_interactions.py`](recombee_interactions.py) generează:

- **21 de utilizatori:** `user_001` .. `user_020` și utilizatorul demonstrativ `demo_user`;
- **153 de interacțiuni `AddDetailView`:**
  - 3 vizualizări inițiale ale lui `demo_user`, toate cărți Harry Potter:
    - *Harry Potter and the Sorcerer's Stone* (`9780439554930`)
    - *Harry Potter and the Chamber of Secrets* (`9780439064866`)
    - *Harry Potter and the Prisoner of Azkaban* (`9780439655484`)
  - 150 de vizualizări aleatorii între utilizatori și cărți din catalog. Generatorul folosește seed-ul fix `42`, deci rezultatul e reproductibil.

Utilizatorii sunt creați automat de Recombee prin `cascade_create=True` la `AddDetailView`. Interacțiunile se trimit în loturi `Batch` de câte 100, adică 2 request-uri HTTP pentru 153 de interacțiuni.

## Rulare

```powershell
pip install recombee-api-client pandas

# credențialele din Recombee Admin UI -> Settings -> API Logins
$env:RECOMBEE_DB = "numele-bazei-de-date"
$env:RECOMBEE_TOKEN = "private-token"
$env:RECOMBEE_REGION = "eu-west"

python recombee_interactions.py
```

## Rezultat

Toate cele 153 de interacțiuni au fost trimise cu succes, în 2 loturi `Batch`:

```
S-au incarcat 6810 item_id-uri unice din 'books.csv'.
Se trimit 153 interactiuni AddDetailView in Recombee...
S-a trimis un lot de 100 interactiuni...
S-a trimis ultimul lot de interactiuni.
Toate interactiunile AddDetailView au fost trimise cu succes!
```

### Recomandări pentru `demo_user`

`RecommendItemsToUser(demo_user, count=5, return_properties=True)` a returnat:

| # | itemId | Titlu | Autor | Categorie |
| --- | --- | --- | --- | --- |
| 1 | `9780439785969` | Harry Potter and the Half-Blood Prince (Book 6) | J.K. Rowling | Juvenile Fiction |
| 2 | `9780439358071` | Harry Potter and the Order of the Phoenix (Book 5) | J.K. Rowling | Juvenile Fiction |
| 3 | `9780687002825` | Exclusion and Embrace | Miroslav Volf | Religion |
| 4 | `9780684813639` | John Adams | David McCullough | Biography & Autobiography |
| 5 | `9780345442741` | Welcome to the Great Mysterious | Lorna Landvik | Fiction |

`demo_user` a vizualizat primele trei cărți Harry Potter, iar primele două recomandări sunt tot din serie: volumele 5 și 6, pe care nu le-a văzut încă. Celelalte trei recomandări sunt mai generale. Avem puține interacțiuni, iar cele ale celorlalți utilizatori sunt aleatorii, deci Recombee nu are încă suficiente date pentru recomandări mai precise.

### Verificare în Recombee Admin UI

În secțiunea **Users** apar cei 21 de utilizatori creați automat (`demo_user`, `user_001` .. `user_020`), iar în detaliul unui utilizator se văd vizualizările (`Views`) înregistrate:

![Utilizatorii și interacțiunile în Recombee Admin UI](recombee_users.png)
