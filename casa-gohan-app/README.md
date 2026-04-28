# Casa Gohan — Japanese Emotions

Casa Gohan è una piattaforma italiana per appassionati di cucina giapponese autentica.
Questo repository è la **tesina universitaria** del corso di Comunicazione & AI: una web app
completa che raccoglie ricette regionali, un glossario di ingredienti, una mappa di negozi
verificati a Milano e un assistente AI che suggerisce cosa cucinare a partire dalla dispensa.

> «御飯 — *gohan*, la parola che in giapponese significa sia *riso cotto* sia *pasto*.»

---

## 1. Stack tecnologico

Stack didattico, scelto per restare leggibile da chi conosce le basi di programmazione:

| Layer        | Tecnologia                         |
| ------------ | ---------------------------------- |
| Backend      | Flask 3 (Python) + Flask-SQLAlchemy |
| Database     | SQLite (`casa_gohan.db`)            |
| Frontend     | HTML5 + CSS3 + JavaScript vanilla   |
| Mappa        | Leaflet.js + OpenStreetMap          |
| Tipografia   | Google Fonts — Noto Serif JP, Inter |
| Server prod  | Gunicorn                            |
| Deploy       | Render.com (alternative: Railway, PythonAnywhere) |

Niente React, niente build step: il codice si legge e si modifica direttamente.

---

## 2. Struttura del progetto

```
casa-gohan-app/
├── app.py                 # Entry point Flask, definisce tutte le route
├── models.py              # Modelli SQLAlchemy (Recipe, Ingredient, Shop, RecipeIngredient)
├── recommender.py         # Logica AI: Jaccard similarity dispensa ↔ ricette
├── seed.py                # Popola casa_gohan.db con 12 ricette + 32 ingredienti + 6 negozi
├── requirements.txt       # Dipendenze Python
├── Procfile               # Comando di avvio per piattaforme Heroku-like
├── render.yaml            # Config one-click deploy su Render
├── casa_gohan.db          # Database SQLite (rigenerato da seed.py)
├── templates/             # Template Jinja2
│   ├── base.html          # Layout comune (navbar, footer, head)
│   ├── index.html         # Home
│   ├── ricette.html       # Catalogo
│   ├── ricetta_detail.html# Dettaglio singola ricetta
│   ├── cosa_cucino.html   # Selettore ingredienti + risultati AI
│   ├── mappa.html         # Mappa Leaflet
│   ├── glossario.html     # Schede ingredienti
│   └── 404.html           # Pagina di errore
├── static/
│   ├── css/style.css      # Tutto lo stile, scritto a mano
│   ├── js/app.js          # Filtri pagine ricette/glossario, mobile nav
│   ├── js/cosa_cucino.js  # Selettore ingredienti + chiamata /api/match
│   ├── js/mappa.js        # Inizializzazione Leaflet, marker, sidebar
│   └── images/
│       └── logo-full.jpg  # Logo Casa Gohan
└── public/images/logo-full.jpg  # Copia del logo (asset originale)
```

---

## 3. Avvio in locale

Requisiti: **Python 3.11** (o successivo).

```bash
# 1. Crea un virtual environment
python -m venv venv

# 2. Attivalo
# - macOS / Linux:
source venv/bin/activate
# - Windows:
venv\Scripts\activate

# 3. Installa le dipendenze
pip install -r requirements.txt

# 4. Popola il database (genera casa_gohan.db)
python seed.py

# 5. Avvia il server di sviluppo
python app.py
```

Apri il browser su <http://localhost:5000>.

Per disattivare il virtualenv: `deactivate`.

---

## 4. Deploy gratuito su Render.com (consigliato)

Render offre un piano gratuito sufficiente per questa demo.

1. **Pubblica il repository su GitHub.**
   ```bash
   git init
   git add .
   git commit -m "Casa Gohan — first deploy"
   git branch -M main
   git remote add origin https://github.com/<tuo-utente>/casa-gohan-app.git
   git push -u origin main
   ```

2. **Vai su <https://render.com> e crea un account gratuito**, collega GitHub.

3. **Dashboard → New → Web Service**, scegli il repo `casa-gohan-app`.

4. Compila i campi:
   - **Name**: `casa-gohan`
   - **Region**: Frankfurt (o quella più vicina)
   - **Branch**: `main`
   - **Runtime**: Python 3
   - **Build Command**:
     ```
     pip install -r requirements.txt && python seed.py
     ```
   - **Start Command**:
     ```
     gunicorn app:app
     ```
   - **Plan**: Free

5. Clicca **Create Web Service**. Render eseguirà build & deploy.
   In ~3 minuti ricevi un URL del tipo `https://casa-gohan.onrender.com`.

> Suggerimento: il file `render.yaml` già presente nel repo permette il deploy
> "Blueprint" senza compilare manualmente i campi.

### 4.1 Aggiornamenti

A ogni `git push origin main` Render rideploya automaticamente.
Il free tier mette in pausa il servizio dopo 15 min di inattività: la prima richiesta
potrebbe impiegare 20-30 secondi a rispondere.

---

## 5. Deploy alternativi

### Railway (<https://railway.app>)

1. New Project → Deploy from GitHub repo.
2. Railway riconosce automaticamente Flask + il `Procfile`.
3. Imposta una variabile (opzionale) `PORT` se richiesto.
4. Sotto **Deploy Settings**, build command: `pip install -r requirements.txt && python seed.py`.

### PythonAnywhere (<https://www.pythonanywhere.com>)

1. Apri una console Bash, clona il repo, crea il virtualenv, installa le dipendenze.
2. Esegui `python seed.py`.
3. Vai su Web → Add a new web app → Manual configuration → Python 3.11.
4. Imposta il *WSGI configuration file* per puntare a `app:app`.
5. Reload e visita `tuoutente.pythonanywhere.com`.

### AWS Lightsail / DigitalOcean Droplet

1. Provisiona una VM Ubuntu 22.04 minima.
2. `apt install python3-venv nginx` + clona il repo.
3. Configura systemd con `gunicorn app:app --bind 127.0.0.1:8000`.
4. Reverse proxy via nginx, certificato TLS con Certbot.

---

## 6. Roadmap tecnica

Idee per evoluzioni successive del progetto, ordinate per fattibilità:

1. **Autenticazione utenti** (Flask-Login + email magic link) per salvare la dispensa.
2. **Espansione del catalogo** a 100 ricette regionali con curatela editoriale.
3. **Integrazione OpenAI** per generare descrizioni AI degli ingredienti su richiesta o
   suggerire variazioni vegane/senza glutine delle ricette.
4. **Funzioni community**: commenti, foto degli utenti, ricette ispirate dalla community.
5. **PWA** con cache offline delle ricette già consultate.
6. **i18n**: versione inglese e giapponese (pre-localizzazione del database già pronta).
7. **Sostituzione SQLite con PostgreSQL** in produzione (Drizzle/SQLAlchemy supportano già il driver).

---

## 7. Crediti

- **Logo, palette, copy, struttura**: progetto Casa Gohan, 2025.
- **Mappe**: [OpenStreetMap](https://www.openstreetmap.org) contributors via [Leaflet.js](https://leafletjs.com).
- **Foto ingredienti e ricette**: [Unsplash](https://unsplash.com), licenza Unsplash.
- **Tutorial video**: canali YouTube Just One Cookbook, Cooking with Dog, Adam Liaw.
- **Tipografia**: [Noto Serif JP](https://fonts.google.com/noto/specimen/Noto+Serif+JP) e
  [Inter](https://fonts.google.com/specimen/Inter), licenza SIL Open Font.

Tesina realizzata nel 2025 per il corso di Comunicazione & Intelligenza Artificiale.
