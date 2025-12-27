# Buchsammlung - Web-Anwendung

Eine Flask-basierte Web-Anwendung zum Verwalten von Buchzusammenfassungen und Notizen.

## Funktionen

- ✅ Bücher und Lehren mit Details hinzufügen
- ✅ Titel, Erklärung, Zusammenfassung und Notizen speichern
- ✅ Bilder hochladen
- ✅ 11 Kategorien zur Auswahl
- ✅ Lesestatus (Möchte ich lesen, In Bearbeitung, Gelesen)
- ✅ Suchfunktion (Titel, Inhalt, Notizen)
- ✅ Sortierung (Datum, Titel A-Z, Kategorie)
- ✅ Kategoriefilter mit Anzahl
- ✅ Übersicht als Inhaltsverzeichnis
- ✅ Detailansicht für jedes Buch
- ✅ PDF-Export einzelner Bücher
- ✅ Bücher bearbeiten und löschen
- ✅ Responsives Design
- ✅ Netzwerkzugriff (von anderen Geräten erreichbar)

## Installation

1. Installiere die benötigten Pakete:
```powershell
pip install -r requirements.txt
```

## Starten

Führe die Anwendung aus:
```powershell
python creater.py
```

Die Anwendung ist dann erreichbar:
- **Lokal:** http://127.0.0.1:5000
- **Im Netzwerk:** http://[DEINE-IP]:5000 (z.B. vom Handy/Tablet)

Um deine IP-Adresse zu finden:
```powershell
ipconfig
```
Suche nach "IPv4-Adresse" unter deinem aktiven Netzwerkadapter.

## Verwendung

1. Öffne http://127.0.0.1:5000 in deinem Browser
2. Klicke auf "+ Neues Buch", um ein Buch hinzuzufügen
3. Fülle die Felder aus (nur Titel ist Pflicht)
4. Wähle Kategorie und Lesestatus
5. Lade optional ein Bild hoch
6. Klicke auf "Buch speichern"
7. Nutze Suchleiste und Sortierung in der Übersicht
8. Filtere nach Kategorien
9. Klicke auf "Details ansehen" für die vollständige Ansicht
10. Exportiere als PDF über den PDF-Export-Button
11. Bearbeite oder lösche Bücher nach Bedarf

## Projektstruktur

```
Zitatesammlung/
├── creater.py              # Haupt-Flask-Anwendung
├── requirements.txt        # Python-Abhängigkeiten
├── buchsammlung.db        # SQLite-Datenbank (wird automatisch erstellt)
├── templates/             # HTML-Templates
│   ├── base.html
│   ├── index.html
│   ├── details.html
│   ├── neu.html
│   ├── bearbeiten.html
│   └── pdf_template.html
└── static/
    ├── css/
    │   └── style.css
    └── uploads/           # Hochgeladene Bilder
```
