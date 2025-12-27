# Google Gemini API Key Setup

## So erhältst du deinen kostenlosen API Key:

1. Gehe zu: https://makersuite.google.com/app/apikey
2. Melde dich mit deinem Google-Konto an
3. Klicke auf "Get API Key" oder "Create API Key"
4. Kopiere den API Key

## API Key in der Anwendung eintragen:

### Option 1: Direkt in creater.py (einfach)
Öffne `creater.py` und suche diese Zeile:
```python
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '')
```

Ändere zu:
```python
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', 'DEIN-API-KEY-HIER')
```

### Option 2: Umgebungsvariable (sicherer)
```powershell
$env:GEMINI_API_KEY = "DEIN-API-KEY-HIER"
python creater.py
```

## Nutzungslimits (Kostenlos):
- 60 Anfragen pro Minute
- Völlig ausreichend für persönliche Nutzung
- Keine Kreditkarte erforderlich

Nach dem Eintragen des API Keys einfach die Anwendung neu starten!
