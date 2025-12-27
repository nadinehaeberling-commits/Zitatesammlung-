# 🚀 Zitatesammlung Online Stellen - Anleitung

## Option 1: Render.com (EMPFOHLEN - Am einfachsten!)

### Schritte:

1. **GitHub Repository erstellen**
   - Gehe zu github.com und erstelle ein neues Repository
   - Lade deinen Code hoch (alle Dateien aus diesem Ordner)

2. **Render.com Account**
   - Gehe zu render.com
   - Melde dich mit GitHub an (kostenlos)

3. **Web Service erstellen**
   - Klicke auf "New +" → "Web Service"
   - Verbinde dein GitHub Repository
   - Render erkennt automatisch deine render.yaml Datei!
   
4. **Deployment starten**
   - Klicke auf "Create Web Service"
   - Warte 2-3 Minuten
   - ✅ Fertig! Du bekommst eine URL wie: `https://zitatesammlung.onrender.com`

### ⚠️ Wichtig bei Render (kostenlose Version):
- Die App "schläft" nach 15 Min Inaktivität
- Erster Aufruf danach dauert ~30 Sekunden
- Perfekt für persönliche Projekte!

---

## Option 2: PythonAnywhere (Alternative)

1. **Account erstellen**
   - Gehe zu pythonanywhere.com
   - Kostenloser Account reicht

2. **Code hochladen**
   - Upload über "Files" Tab
   - Oder via Git clone

3. **Web App konfigurieren**
   - "Web" Tab → "Add new web app"
   - Wähle Flask
   - Setze Working Directory und WSGI file

4. **Datenbank initialisieren**
   - In der Bash Console: `python creater.py`

✅ URL: `https://deinusername.pythonanywhere.com`

---

## 📝 Was ich vorbereitet habe:

✅ `requirements.txt` - Mit gunicorn für Production Server
✅ `Procfile` - Für Render/Heroku Deployment  
✅ `render.yaml` - Automatische Konfiguration für Render
✅ `.gitignore` - Damit nicht alles hochgeladen wird

## 🔑 Noch zu tun:

1. **Umgebungsvariablen setzen** (bei Render im Dashboard):
   - `SECRET_KEY`: Ein zufälliger String
   - `GEMINI_API_KEY`: Dein Gemini API Key (falls du die KI nutzt)

2. **Optional**: Datenbank auf PostgreSQL umstellen für größere Projekte

---

## 💰 Kosten: 0€

Beide Optionen sind komplett kostenlos für kleine Apps!
