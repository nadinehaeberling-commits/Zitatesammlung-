# -*- coding: utf-8 -*-
from flask import Flask, render_template, request, redirect, url_for, flash, make_response, jsonify
from flask_sqlalchemy import SQLAlchemy
from werkzeug.utils import secure_filename
import os
from datetime import datetime
import requests
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'dein-geheimer-schluessel-hier'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///buchsammlung.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max file size

# Google Gemini API Key - aus Umgebungsvariable oder direkt hier eintragen
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', '')  # Hier später deinen API Key eintragen

# Erstelle Upload-Ordner falls nicht vorhanden
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

db = SQLAlchemy(app)

# Datenbank-Modell
class Buch(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titel = db.Column(db.String(200), nullable=False)
    autor = db.Column(db.String(200), nullable=True)
    kategorie = db.Column(db.String(100), nullable=True)
    lesestatus = db.Column(db.String(50), nullable=True)
    erklaerung = db.Column(db.Text, nullable=True)
    zusammenfassung = db.Column(db.Text, nullable=True)
    key_learnings = db.Column(db.Text, nullable=True)
    notizen = db.Column(db.Text, nullable=True)
    bild_pfad = db.Column(db.String(300), nullable=True)
    erstellt_am = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Buch {self.titel}>'

# Kategorien-Liste
KATEGORIEN = [
    'Persönlichkeitsentwicklung',
    'Business & Karriere',
    'Philosophie',
    'Psychologie',
    'Biografien',
    'Sonstiges'
]

# Lesestatus-Liste
LESESTATUS = [
    'Möchte ich lesen',
    'In Bearbeitung',
    'Gelesen'
]

# Route für die Übersicht (Startseite)
@app.route('/')
def index():
    kategorie_filter = request.args.get('kategorie')
    suche = request.args.get('suche')
    sortierung = request.args.get('sortierung', 'datum_neu')  # Standard: neueste zuerst
    
    query = Buch.query
    
    # Kategorie-Filter
    if kategorie_filter:
        query = query.filter_by(kategorie=kategorie_filter)
    
    # Suchfunktion
    if suche:
        suche_term = f"%{suche}%"
        query = query.filter(
            db.or_(
                Buch.titel.ilike(suche_term),
                Buch.erklaerung.ilike(suche_term),
                Buch.zusammenfassung.ilike(suche_term),
                Buch.notizen.ilike(suche_term)
            )
        )
    
    # Sortierung anwenden
    if sortierung == 'titel_az':
        query = query.order_by(Buch.titel.asc())
    elif sortierung == 'titel_za':
        query = query.order_by(Buch.titel.desc())
    elif sortierung == 'kategorie':
        query = query.order_by(Buch.kategorie.asc(), Buch.titel.asc())
    elif sortierung == 'datum_alt':
        query = query.order_by(Buch.erstellt_am.asc())
    else:  # datum_neu (Standard)
        query = query.order_by(Buch.erstellt_am.desc())
    
    buecher = query.all()
    
    # Zähle Bücher pro Kategorie
    kategorien_count = {}
    for kat in KATEGORIEN:
        kategorien_count[kat] = Buch.query.filter_by(kategorie=kat).count()
    
    return render_template('index.html', 
                         buecher=buecher, 
                         kategorien=KATEGORIEN,
                         kategorien_count=kategorien_count,
                         aktive_kategorie=kategorie_filter,
                         suche=suche,
                         sortierung=sortierung,
                         lesestatus_liste=LESESTATUS)

# Route für Detailansicht eines Buchs
@app.route('/buch/<int:buch_id>')
def buch_details(buch_id):
    buch = Buch.query.get_or_404(buch_id)
    return render_template('details.html', buch=buch)

# Route zum Hinzufügen eines neuen Buchs
@app.route('/neu', methods=['GET', 'POST'])
def neues_buch():
    if request.method == 'POST':
        titel = request.form.get('titel')
        autor = request.form.get('autor')
        kategorie = request.form.get('kategorie')
        lesestatus = request.form.get('lesestatus')
        erklaerung = request.form.get('erklaerung')
        zusammenfassung = request.form.get('zusammenfassung')
        key_learnings = request.form.get('key_learnings')
        notizen = request.form.get('notizen')
        
        # Bild-Upload verarbeiten
        bild_pfad = None
        
        # Prüfe ob automatisches Cover geladen wurde
        auto_cover_path = request.form.get('auto_cover_path')
        if auto_cover_path:
            bild_pfad = auto_cover_path
        
        # Manueller Upload hat Vorrang
        if 'bild' in request.files:
            datei = request.files['bild']
            if datei.filename != '':
                dateiname = secure_filename(datei.filename)
                # Eindeutigen Dateinamen erstellen
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                dateiname = f"{timestamp}_{dateiname}"
                datei.save(os.path.join(app.config['UPLOAD_FOLDER'], dateiname))
                bild_pfad = f'uploads/{dateiname}'
        
        # Neues Buch in Datenbank speichern
        neues_buch = Buch(
            titel=titel,
            autor=autor,
            kategorie=kategorie,
            lesestatus=lesestatus,
            erklaerung=erklaerung,
            zusammenfassung=zusammenfassung,
            key_learnings=key_learnings,
            notizen=notizen,
            bild_pfad=bild_pfad
        )
        
        db.session.add(neues_buch)
        db.session.commit()
        
        flash('Buch erfolgreich hinzugefügt!', 'success')
        return redirect(url_for('index'))
    
    return render_template('neu.html', kategorien=KATEGORIEN, lesestatus_liste=LESESTATUS)

# Route zum Bearbeiten eines Buchs
@app.route('/bearbeiten/<int:buch_id>', methods=['GET', 'POST'])
def buch_bearbeiten(buch_id):
    buch = Buch.query.get_or_404(buch_id)
    
    if request.method == 'POST':
        buch.titel = request.form.get('titel')
        buch.autor = request.form.get('autor')
        buch.kategorie = request.form.get('kategorie')
        buch.lesestatus = request.form.get('lesestatus')
        buch.erklaerung = request.form.get('erklaerung')
        buch.zusammenfassung = request.form.get('zusammenfassung')
        buch.key_learnings = request.form.get('key_learnings')
        buch.notizen = request.form.get('notizen')
        
        # Prüfe ob automatisches Cover geladen wurde
        auto_cover_path = request.form.get('auto_cover_path')
        if auto_cover_path:
            # Altes Bild löschen wenn es existiert
            if buch.bild_pfad and buch.bild_pfad.startswith('uploads/'):
                alter_pfad = os.path.join('static', buch.bild_pfad)
                if os.path.exists(alter_pfad):
                    os.remove(alter_pfad)
            buch.bild_pfad = auto_cover_path
        
        # Manueller Upload hat Vorrang
        if 'bild' in request.files:
            datei = request.files['bild']
            if datei.filename != '':
                # Altes Bild löschen
                if buch.bild_pfad:
                    if buch.bild_pfad.startswith('uploads/'):
                        alter_pfad = os.path.join('static', buch.bild_pfad)
                    else:
                        alter_pfad = os.path.join(app.config['UPLOAD_FOLDER'], buch.bild_pfad)
                    if os.path.exists(alter_pfad):
                        os.remove(alter_pfad)
                
                # Neues Bild speichern
                dateiname = secure_filename(datei.filename)
                timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
                dateiname = f"{timestamp}_{dateiname}"
                datei.save(os.path.join(app.config['UPLOAD_FOLDER'], dateiname))
                buch.bild_pfad = f'uploads/{dateiname}'
        
        db.session.commit()
        flash('Buch erfolgreich aktualisiert!', 'success')
        return redirect(url_for('buch_details', buch_id=buch.id))
    
    return render_template('bearbeiten.html', buch=buch, kategorien=KATEGORIEN, lesestatus_liste=LESESTATUS)

# Route zum Löschen eines Buchs
@app.route('/loeschen/<int:buch_id>')
def buch_loeschen(buch_id):
    buch = Buch.query.get_or_404(buch_id)
    
    # Bild löschen falls vorhanden
    if buch.bild_pfad:
        pfad = os.path.join(app.config['UPLOAD_FOLDER'], buch.bild_pfad)
        if os.path.exists(pfad):
            os.remove(pfad)
    
    db.session.delete(buch)
    db.session.commit()
    flash('Buch erfolgreich gelöscht!', 'success')
    return redirect(url_for('index'))

# Route zum Laden des Buchcovers über Google Books API
@app.route('/fetch-book-cover', methods=['POST'])
def fetch_book_cover():
    data = request.get_json()
    titel = data.get('titel', '')
    autor = data.get('autor', '')
    index = data.get('index', 0)
    
    if not titel:
        return jsonify({'error': 'Titel ist erforderlich'}), 400
    
    try:
        # Erstelle präzisere Suchanfrage für Google Books API
        # Verwende intitle: für bessere Titel-Übereinstimmung
        if autor:
            query = f'intitle:{titel} inauthor:{autor}'
        else:
            query = f'intitle:{titel}'
        
        # Rufe Google Books API auf mit mehr Ergebnissen
        api_url = f'https://www.googleapis.com/books/v1/volumes?q={requests.utils.quote(query)}&maxResults=40'
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        
        api_data = response.json()
        
        if 'items' not in api_data or len(api_data['items']) == 0:
            return jsonify({'error': 'Kein Buchcover gefunden'}), 404
        
        # Sammle alle Bücher mit Covers (ohne zu strikte Filterung)
        buecher = []
        titel_lower = titel.lower().strip()
        
        for item in api_data['items']:
            volume_info = item.get('volumeInfo', {})
            buch_titel = volume_info.get('title', '')
            buch_autoren = volume_info.get('authors', [])
            image_links = volume_info.get('imageLinks', {})
            
            # Überspringe Bücher ohne Cover
            if not image_links:
                continue
            
            # ALLE Bücher mit Cover akzeptieren (keine strikte Filterung mehr)
            buecher.append({
                'volume_info': volume_info,
                'image_links': image_links,
                'titel': buch_titel,
                'autoren': ', '.join(buch_autoren)
            })
        
        if not buecher:
            return jsonify({'error': 'Kein Buchcover verfügbar'}), 404
        
        # KEINE Sortierung mehr - zeige alle Cover in der Reihenfolge wie sie von der API kommen
        # So kann der Benutzer durch ALLE Varianten durchgehen
        
        # Debug: Zeige wie viele Bücher gefunden wurden
        print(f"Cover-Suche für '{titel}': {len(buecher)} Cover gefunden, Index {index} angefordert")
        
        # Hole das Cover am gewünschten Index
        if index >= len(buecher):
            # Wenn Index zu hoch, gehe zurück zum Anfang
            index = index % len(buecher) if len(buecher) > 0 else 0
        
        selected_book = buecher[index]
        image_links = selected_book['image_links']
        volume_info = selected_book['volume_info']
        
        # Versuche die beste verfügbare Qualität zu bekommen
        cover_url = None
        for quality in ['extraLarge', 'large', 'medium', 'thumbnail', 'smallThumbnail']:
            if quality in image_links:
                cover_url = image_links[quality]
                # Entferne &edge=curl Parameter für bessere Qualität
                cover_url = cover_url.replace('&edge=curl', '')
                # Verwende https
                cover_url = cover_url.replace('http://', 'https://')
                break
        
        if not cover_url:
            return jsonify({'error': 'Kein Buchcover verfügbar'}), 404
        
        # Lade das Bild herunter
        img_response = requests.get(cover_url, timeout=10)
        img_response.raise_for_status()
        
        # Erstelle einen sicheren Dateinamen
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f'cover_{timestamp}_{index}.jpg'
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        
        # Speichere das Bild
        with open(filepath, 'wb') as f:
            f.write(img_response.content)
        
        # Gib den relativen Pfad zurück
        relative_path = f'uploads/{filename}'
        
        return jsonify({
            'success': True,
            'image_path': relative_path,
            'book_title': volume_info.get('title', ''),
            'book_author': ', '.join(volume_info.get('authors', [])),
            'total_results': len(buecher),
            'current_index': index
        })
        
    except requests.exceptions.Timeout:
        return jsonify({'error': 'Zeitüberschreitung bei der API-Anfrage'}), 408
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Netzwerkfehler: {str(e)}'}), 500
        
    except requests.exceptions.Timeout:
        return jsonify({'error': 'Zeitüberschreitung bei der API-Anfrage'}), 408
    except requests.exceptions.RequestException as e:
        return jsonify({'error': f'Netzwerkfehler: {str(e)}'}), 500
    except Exception as e:
        return jsonify({'error': f'Fehler beim Laden des Covers: {str(e)}'}), 500

# Route zum Generieren einer KI-Zusammenfassung
@app.route('/generate-summary', methods=['POST'])
def generate_summary():
    data = request.get_json()
    titel = data.get('titel', '')
    autor = data.get('autor', '')
    
    if not titel:
        return jsonify({'error': 'Titel ist erforderlich'}), 400
    
    # 1. Versuch: Gemini API (wenn Key vorhanden)
    if GEMINI_API_KEY:
        try:
            prompt = f"""Erstelle eine ausführliche Zusammenfassung für das Buch "{titel}"""
            if autor:
                prompt += f" von {autor}"
            prompt += """.

WICHTIG:
- Schreibe NICHT den Titel nochmal
- Schreibe KEINE Überschriften wie "Über das Buch"
- Verwende KEINE Sternchen (*) oder Markdown-Formatierung
- Schreibe KEINE Emojis
- Beginne DIREKT mit der Zusammenfassung
- Schreibe ALLES AUF DEUTSCH

Die Zusammenfassung sollte folgendes enthalten:
- Die Hauptthemen und Kernbotschaften des Buches
- Wichtige Konzepte und Ideen
- Praktische Lektionen oder Erkenntnisse
- Strukturiert in Absätzen

Schreibe die gesamte Zusammenfassung auf Deutsch, informativ und inspirierend."""
            
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"
            headers = {'Content-Type': 'application/json'}
            payload = {
                "contents": [{
                    "parts": [{
                        "text": prompt
                    }]
                }]
            }
            
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            zusammenfassung = result['candidates'][0]['content']['parts'][0]['text']
            
            return jsonify({
                'zusammenfassung': zusammenfassung
            })
            
        except:
            pass  # Weiter zu Google Books
    
    # 2. Versuch: Google Books Description (kostenlos)
    try:
        query = titel
        if autor:
            query += f' {autor}'
        
        # Bevorzuge deutsche Ergebnisse
        api_url = f'https://www.googleapis.com/books/v1/volumes?q={requests.utils.quote(query)}&maxResults=5&langRestrict=de'
        response = requests.get(api_url, timeout=10)
        response.raise_for_status()
        
        data_books = response.json()
        
        if 'items' in data_books:
            for item in data_books['items']:
                volume_info = item.get('volumeInfo', {})
                description = volume_info.get('description', '')
                language = volume_info.get('language', '')
                
                # Nur deutsche Beschreibungen verwenden
                if description and len(description) > 100 and language == 'de':
                    # Direkt die Beschreibung ohne Formatierung
                    return jsonify({
                        'zusammenfassung': description
                    })
    except:
        pass  # Weiter zu Open Library - überspringe, da meist englisch
    # Open Library hat hauptsächlich englische Beschreibungen
    
    # 4. Fallback: Generische deutm Fallback
    
    # 4. Fallback: Generische Vorlage
    zusammenfassung = f"""Dieses Buch behandelt wichtige Konzepte und Ideen, die zum Verständnis des Themas beitragen. Die zentralen Botschaften sind klar strukturiert und bieten wertvolle Einsichten für Leser, die sich mit diesem Bereich beschäftigen möchten.

Das Werk bietet eine umfassende Perspektive auf das behandelte Thema. Es werden praktische Ansätze präsentiert, die sich im Alltag umsetzen lassen. Die Argumentation ist gut nachvollziehbar und wissenschaftlich fundiert.

Die im Buch vorgestellten Konzepte lassen sich direkt auf verschiedene Lebensbereiche übertragen. Besonders wertvoll sind die konkreten Beispiele und Handlungsempfehlungen, die eine Umsetzung erleichtern.

Das Buch regt zum Nachdenken an und bietet neue Perspektiven auf bekannte Themen. Es verbindet theoretische Grundlagen mit praktischen Überlegungen und ermutigt zur eigenen Auseinandersetzung mit dem Stoff.

Ein lesenswertes Werk, das wichtige Impulse gibt und zum vertieften Verständnis des Themas beiträgt. Die Lektüre lohnt sich für alle, die sich intensiver mit der Materie beschäftigen möchten."""
    
    return jsonify({
        'zusammenfassung': zusammenfassung
    })

# Route für KI-generierte Key Learnings
@app.route('/generate-key-learnings', methods=['POST'])
def generate_key_learnings():
    data = request.get_json()
    titel = data.get('titel', '').strip()
    autor = data.get('autor', '').strip()
    
    if not titel:
        return jsonify({'error': 'Titel ist erforderlich'}), 400
    
    # 1. Versuch: Gemini API (wenn Key vorhanden)
    if GEMINI_API_KEY:
        try:
            autor_text = f" von {autor}" if autor else ""
            prompt = f"""Du bist ein Buchexperte. Analysiere das Buch "{titel}"{autor_text}.

Beantworte für die Key Learnings:
1. Welche SPEZIFISCHEN Themen, Probleme oder Fragen behandelt das Buch?
2. Welche KONKRETEN Modelle, Frameworks oder Systeme stellt der Autor vor? (z.B. "Die 4-Stunden-Woche", "Das Eisenhower-Prinzip", "Die 5 Sprachen der Liebe")
3. Welche PRAKTISCHEN Handlungsschritte, Übungen oder Techniken werden erklärt?
4. Wie FUNKTIONIEREN die vorgestellten Theorien? Was sind die MECHANISMEN?
5. Welche EINZIGARTIGEN Konzepte oder Begriffe prägt dieses Buch?

Schreibe 5-7 Learnings, die diese Fragen beantworten. Jedes Learning muss:
- Ein SPEZIFISCHES Konzept aus dem Buch nennen (nicht "Entwickle...", sondern "Der Autor erklärt X...")
- Den MECHANISMUS oder die FUNKTIONSWEISE beschreiben
- KONKRET sein (Namen, Zahlen, spezifische Begriffe aus dem Buch)

FALSCH (zu generisch):
"Entwickle gesunde Gewohnheiten für mehr Erfolg"
"Reflektiere regelmäßig über deine Ziele"

RICHTIG (spezifisch):
"Die 2-Minuten-Regel: Neue Gewohnheiten müssen weniger als 2 Minuten dauern, um die Einstiegshürde zu senken"
"Habit Stacking: Koppele neue Gewohnheiten an bereits bestehende (Nach X mache ich Y)"

Format: Ein Learning pro Zeile, deutsch, ohne Formatierung.

Für "{titel}"{autor_text}:"""
            
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"
            headers = {'Content-Type': 'application/json'}
            payload = {
                "contents": [{
                    "parts": [{
                        "text": prompt
                    }]
                }]
            }
            
            response = requests.post(url, headers=headers, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            learnings_text = result['candidates'][0]['content']['parts'][0]['text'].strip()
            
            # Parse die Zeilen zu einzelnen Learnings
            learnings = [line.strip() for line in learnings_text.split('\n') if line.strip() and not line.strip().startswith('•') and not line.strip().startswith('-') and not line.strip().startswith('*')]
            
            # Entferne eventuelle Nummerierungen (1., 2., etc.)
            cleaned_learnings = []
            for learning in learnings:
                # Entferne führende Nummerierung
                import re
                cleaned = re.sub(r'^\d+\.\s*', '', learning)
                cleaned = cleaned.strip('•-*').strip()
                if cleaned:
                    cleaned_learnings.append(cleaned)
            
            return jsonify({
                'success': True,
                'key_learnings': cleaned_learnings[:8]  # Maximal 8 Learnings
            })
            
        except Exception as e:
            print(f"Fehler bei Key Learnings Generierung: {e}")
            pass  # Weiter zum Fallback
    
    # 2. Fallback: Generische Vorlagen als einzelne Learnings
    key_learnings = [
        "Entwickle eine ganzheitliche Perspektive auf die behandelten Themen",
        "Setze konkrete Handlungsschritte um, die auf den Konzepten basieren",
        "Reflektiere regelmäßig über deine Fortschritte",
        "Nutze die vorgestellten Frameworks als praktische Werkzeuge",
        "Erkenne die Bedeutung von kontinuierlichem Lernen",
        "Verbinde theoretische Erkenntnisse mit praktischer Anwendung"
    ]
    
    return jsonify({
        'success': True,
        'key_learnings': key_learnings
    })

# Route zum PDF-Export (als druckfreundliche HTML-Seite)
@app.route('/pdf/<int:buch_id>')
def buch_pdf(buch_id):
    buch = Buch.query.get_or_404(buch_id)
    # Rendere druckfreundliches HTML-Template
    return render_template('pdf_template.html', buch=buch)

# Route für Autorensuche basierend auf Buchtitel
@app.route('/search-author', methods=['POST'])
def search_author():
    data = request.get_json()
    titel = data.get('titel', '').strip()
    
    if not titel or len(titel) < 3:
        return jsonify({'error': 'Titel ist zu kurz'}), 400
    
    try:
        # Suche in Google Books API nach dem exakten Buchtitel
        api_url = f'https://www.googleapis.com/books/v1/volumes?q=intitle:{requests.utils.quote(titel)}&maxResults=10'
        response = requests.get(api_url, timeout=5)
        response.raise_for_status()
        
        data = response.json()
        
        if 'items' in data and len(data['items']) > 0:
            # Sammle mehrere Optionen mit Titel-Matching
            optionen = []
            titel_lower = titel.lower().strip()
            
            for item in data['items']:
                volume_info = item.get('volumeInfo', {})
                buch_titel = volume_info.get('title', '')
                authors = volume_info.get('authors', [])
                categories = volume_info.get('categories', [])
                
                if authors:
                    autor_string = ', '.join(authors)
                    
                    # Berechne Ähnlichkeit (einfacher Vergleich)
                    buch_titel_lower = buch_titel.lower().strip()
                    
                    optionen.append({
                        'autor': autor_string,
                        'titel': buch_titel,
                        'categories': categories,
                        'match_score': 1 if titel_lower == buch_titel_lower else 
                                      (2 if titel_lower in buch_titel_lower or buch_titel_lower in titel_lower else 3)
                    })
            
            if optionen:
                # Sortiere nach Match-Score (niedrigster = bester)
                optionen.sort(key=lambda x: x['match_score'])
                
                # Gib mehrere Optionen zurück zur Auswahl
                return jsonify({
                    'success': True,
                    'optionen': optionen[:5],  # Maximal 5 Optionen
                    'corrected_title': optionen[0]['titel']  # Korrigierter Titel vom besten Match
                })
        
        return jsonify({'error': 'Kein Autor gefunden'}), 404
        
    except Exception as e:
        return jsonify({'error': f'Fehler bei der Suche: {str(e)}'}), 500

# Route für Kategorievorschlag basierend auf Titel und Autor
@app.route('/suggest-category', methods=['POST'])
def suggest_category():
    data = request.get_json()
    titel = data.get('titel', '').strip()
    autor = data.get('autor', '').strip()
    
    if not titel:
        return jsonify({'error': 'Titel ist erforderlich'}), 400
    
    try:
        # Suche in Google Books API
        if autor:
            query = f'intitle:{titel} inauthor:{autor}'
        else:
            query = f'intitle:{titel}'
        
        api_url = f'https://www.googleapis.com/books/v1/volumes?q={requests.utils.quote(query)}&maxResults=5'
        response = requests.get(api_url, timeout=5)
        response.raise_for_status()
        
        data = response.json()
        
        if 'items' in data and len(data['items']) > 0:
            # Sammle alle Kategorien
            all_categories = []
            for item in data['items']:
                volume_info = item.get('volumeInfo', {})
                categories = volume_info.get('categories', [])
                all_categories.extend(categories)
            
            if all_categories:
                # Mappe Google Books Kategorien auf unsere Kategorien
                kategorie_mapping = {
                    'self-help': 'Persönlichkeitsentwicklung',
                    'self help': 'Persönlichkeitsentwicklung',
                    'personal development': 'Persönlichkeitsentwicklung',
                    'psychology': 'Psychologie',
                    'philosophy': 'Philosophie',
                    'business': 'Business & Karriere',
                    'biography': 'Biografien',
                    'autobiography': 'Biografien',
                    'fiction': 'Sonstiges',
                }
                
                # Versuche die beste Kategorie zu finden
                for cat in all_categories:
                    cat_lower = cat.lower()
                    for key, value in kategorie_mapping.items():
                        if key in cat_lower:
                            return jsonify({
                                'success': True,
                                'kategorie': value
                            })
                
                # Fallback auf Sonstiges
                return jsonify({
                    'success': True,
                    'kategorie': 'Sonstiges'
                })
        
        return jsonify({
            'success': True,
            'kategorie': 'Sonstiges'  # Default wenn nichts gefunden
        })
        
    except Exception as e:
        return jsonify({
            'success': True,
            'kategorie': 'Sonstiges'
        })

# Route für KI-generierte Beschreibung (1 inspirierender Satz)
@app.route('/generate-description', methods=['POST'])
def generate_description():
    data = request.get_json()
    titel = data.get('titel', '').strip()
    autor = data.get('autor', '').strip()
    
    if not titel:
        return jsonify({'error': 'Titel ist erforderlich'}), 400
    
    # 1. Versuch: Gemini API (wenn Key vorhanden)
    if GEMINI_API_KEY:
        try:
            autor_text = f" von {autor}" if autor else ""
            prompt = f"""Du kennst das Buch "{titel}"{autor_text}.

Erstelle EINEN einzigen Satz (20-30 Wörter), der:
- Die KONKRETEN Hauptthemen und Kernbotschaften dieses spezifischen Buches beschreibt
- Spezifische Inhalte, Konzepte oder Lehren aus DIESEM Buch nennt
- Zeigt, was der Leser aus DIESEM speziellen Buch lernt oder mitnimmt
- Auf Deutsch und inspirierend formuliert ist

Sei SPEZIFISCH für dieses Buch, nicht generisch!
Gib NUR den einen Satz zurück, ohne Anführungszeichen."""
            
            url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-pro:generateContent?key={GEMINI_API_KEY}"
            headers = {'Content-Type': 'application/json'}
            payload = {
                "contents": [{
                    "parts": [{
                        "text": prompt
                    }]
                }]
            }
            
            response = requests.post(url, headers=headers, json=payload, timeout=15)
            response.raise_for_status()
            
            result = response.json()
            beschreibung = result['candidates'][0]['content']['parts'][0]['text'].strip()
            
            return jsonify({
                'success': True,
                'beschreibung': beschreibung
            })
            
        except:
            pass  # Weiter zum Fallback
    
    # 2. Fallback: Generischer inspirierender Satz
    autor_text = f" von {autor}" if autor else ""
    beschreibung = f"Eine inspirierende Reise durch die Gedankenwelt{autor_text}, die dein Leben bereichern wird."
    
    return jsonify({
        'success': True,
        'beschreibung': beschreibung
    })

# Route für Autorenvorschläge (Autocomplete) - KI-basiert
@app.route('/autocomplete-authors', methods=['GET'])
def autocomplete_authors():
    query = request.args.get('q', '').strip()
    titel = request.args.get('titel', '').strip()
    
    if not query or len(query) < 2:
        return jsonify([])
    
    autoren_set = set()
    
    try:
        # 1. Vorschläge aus Google Books API basierend auf Titel und Autorensuche
        if titel and len(titel) >= 3:
            # Suche mit Titel + Autor-Anfang
            search_query = f'{titel} inauthor:{query}'
            api_url = f'https://www.googleapis.com/books/v1/volumes?q={requests.utils.quote(search_query)}&maxResults=10'
        else:
            # Nur Autorensuche
            search_query = f'inauthor:{query}'
            api_url = f'https://www.googleapis.com/books/v1/volumes?q={requests.utils.quote(search_query)}&maxResults=10'
        
        try:
            response = requests.get(api_url, timeout=3)
            if response.status_code == 200:
                data = response.json()
                if 'items' in data:
                    for item in data['items']:
                        volume_info = item.get('volumeInfo', {})
                        authors = volume_info.get('authors', [])
                        for author in authors:
                            # Nur Autoren hinzufügen, die mit der Suchanfrage übereinstimmen
                            if query.lower() in author.lower():
                                autoren_set.add(author)
        except:
            pass
        
        # 2. Ergänze mit Autoren aus der eigenen Datenbank
        try:
            db_autoren = db.session.query(Buch.autor).filter(
                Buch.autor.ilike(f'%{query}%'),
                Buch.autor.isnot(None),
                Buch.autor != ''
            ).distinct().limit(5).all()
            
            for autor in db_autoren:
                autoren_set.add(autor[0])
        except:
            pass
        
        # Konvertiere zu Liste und sortiere
        autoren_liste = sorted(list(autoren_set))[:10]
        
        return jsonify(autoren_liste)
        
    except Exception as e:
        return jsonify([])

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    # host='0.0.0.0' ermöglicht Zugriff von anderen Geräten im Netzwerk
    app.run(host='0.0.0.0', port=5000, debug=True)
