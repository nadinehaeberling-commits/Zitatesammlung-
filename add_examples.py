import sys
sys.path.insert(0, 'c:/Users/nadin/OneDrive/weiteres/Dokumente/Python-Projekte/Zitatesammlung')

from creater import app, db, Buch
from datetime import datetime

with app.app_context():
    # Buch 1: Das Café am Rande der Welt
    buch1 = Buch(
        titel='Das Café am Rande der Welt',
        kategorie='Persönlichkeitsentwicklung',
        lesestatus='Gelesen',
        erklaerung='Ein philosophisches Buch über die großen Fragen des Lebens: Warum bin ich hier? Habe ich Angst vor dem Tod? Führe ich ein erfülltes Leben?',
        zusammenfassung='''John, ein gestresster Werbemanager, landet durch Zufall in einem mysteriösen Café. 
        
Auf der Speisekarte stehen drei Fragen:
- Warum bist du hier?
- Hast du Angst vor dem Tod?
- Führst du ein erfülltes Leben?

Diese Fragen bringen ihn dazu, sein Leben zu überdenken. Im Gespräch mit der Kellnerin Casey, dem Koch Mike und der Schildkröte lernt er wichtige Lektionen:

• Finde deinen "Reason For Existence" (ZDE - Zweck der Existenz)
• Leben ist wie ein Fluss - manchmal muss man sich treiben lassen
• Angst vor dem Tod verschwindet, wenn man sein Leben wirklich lebt
• Kleine Momente können das ganze Leben verändern

Das Buch lehrt, dass es nie zu spät ist, sein Leben neu auszurichten und den eigenen Sinn zu finden.''',
        notizen='''Persönliche Erkenntnisse:
        
Die drei Fragen sind so einfach und doch so kraftvoll. Besonders die Frage "Warum bin ich hier?" hat mich zum Nachdenken gebracht.

Die Metapher mit dem Fluss gefällt mir sehr - manchmal versuche ich zu sehr, alles zu kontrollieren, anstatt mich vom Leben tragen zu lassen.

WICHTIG: Den eigenen ZDE (Zweck der Existenz) regelmäßig überprüfen!

Lieblingszitat: "Der Sinn des Lebens ist ein Leben mit Sinn."

Anwendung im Alltag:
- Jeden Morgen fragen: Was ist heute wirklich wichtig?
- Weniger planen, mehr erleben
- Mutige Entscheidungen treffen''',
        erstellt_am=datetime.now()
    )
    
    # Buch 2: Die 1% Methode
    buch2 = Buch(
        titel='Die 1% Methode - Minimale Veränderung, maximale Wirkung',
        kategorie='Persönlichkeitsentwicklung',
        lesestatus='In Bearbeitung',
        erklaerung='James Clear zeigt, wie kleine, kontinuierliche Verbesserungen von nur 1% pro Tag zu außergewöhnlichen Ergebnissen führen.',
        zusammenfassung='''Kernprinzip: Jeden Tag 1% besser werden führt nach einem Jahr zu 37-facher Verbesserung!

Die 4 Gesetze der Verhaltensänderung:
1. Mach es offensichtlich (Cue)
2. Mach es attraktiv (Craving)
3. Mach es einfach (Response)
4. Mach es befriedigend (Reward)

Wichtige Konzepte:
• Gewohnheiten sind wie Zinseszins der Selbstverbesserung
• Fokus auf Systeme, nicht auf Ziele
• Identity-based habits: Werde die Person, die du sein willst
• Das Plateau der latenten Potenziale: Erfolg braucht Zeit
• Environment Design: Gestalte deine Umgebung für Erfolg

Atomic Habits Formel:
- Vermeide Verhaltensveränderung durch Motivation allein
- Baue Gewohnheiten in deine Identität ein
- Kleine Veränderungen, die täglich umgesetzt werden, führen zu bemerkenswerten Ergebnissen

Der 2-Minuten-Regel: Neue Gewohnheiten sollten nicht länger als 2 Minuten dauern.''',
        notizen='''Meine Umsetzung:

Gewohnheiten die ich aufbauen will:
✓ Jeden Morgen 5 Minuten meditieren (mach es offensichtlich: Kissen liegt bereit)
✓ 10 Seiten lesen vor dem Schlafen
✓ Nach dem Aufstehen ein Glas Wasser trinken

Habit Stacking Beispiele:
- Nach dem Kaffee → 10 Minuten Journaling
- Nach dem Mittagessen → 10 Minuten Spaziergang
- Nach dem Zähneputzen → Dankbarkeitstagebuch

Die Idee mit der Identität ist genial: "Ich bin jemand, der jeden Tag liest" statt "Ich will mehr lesen"

Challenge: 30 Tage lang jeden Tag 1% besser werden in einem Bereich!''',
        erstellt_am=datetime.now()
    )
    
    # Buch 3: Der Alchemist
    buch3 = Buch(
        titel='Der Alchemist',
        kategorie='Philosophie',
        lesestatus='Gelesen',
        erklaerung='Eine zeitlose Parabel von Paulo Coelho über einen andalusischen Hirten auf der Suche nach seinem Schicksal und seinen Träumen.',
        zusammenfassung='''Santiago, ein junger Hirte aus Andalusien, träumt wiederholt von einem Schatz bei den Pyramiden Ägyptens. Eine Zigeunerin und ein mysteriöser König ermutigen ihn, seinem "persönlichen Lebensplan" zu folgen.

Seine Reise führt ihn durch:
• Nordafrika, wo er alles verliert und als Kristallhändler arbeitet
• Die Wüste mit einer Karawane
• Eine Oase, wo er Fatima, seine große Liebe, trifft
• Die Begegnung mit dem Alchemisten, der ihn lehrt

Zentrale Lehren:
"Wenn du etwas wirklich willst, dann wird das ganze Universum daran mitwirken, dass du es erreichst."

• Höre auf dein Herz
• Folge deinen Träumen, egal wie unmöglich sie erscheinen
• Der Weg ist genauso wichtig wie das Ziel
• Die "Weltenseele" verbindet alles
• Manchmal liegt der größte Schatz dort, wo die Reise begann

Am Ende findet Santiago den Schatz - aber nicht dort, wo er dachte. Die wahre Erkenntnis: Die Reise selbst hat ihn transformiert.''',
        notizen='''Eines meiner Lieblingsbücher überhaupt!

Was mich besonders berührt hat:
- Die Botschaft, dass das Universum uns hilft, wenn wir unserem Herzen folgen
- Santiago gibt mehrmals fast auf, macht aber weiter
- Die Liebe zu Fatima und dass sie ihn gehen lässt

Meine persönlichen Lebensträume:
1. [Hier meine eigenen Träume einfügen]
2. Mehr reisen und andere Kulturen erleben
3. Ein erfülltes Leben führen

"Omens" - Zeichen im Leben:
Ich will mehr auf die kleinen Zeichen im Leben achten, die mir den Weg weisen.

Die Geschichte mit dem Schatz, der die ganze Zeit zu Hause war, ist so symbolisch - manchmal suchen wir in der Ferne, was direkt vor uns liegt.

TO DO: Meinem Herzen mehr vertrauen!''',
        erstellt_am=datetime.now()
    )
    
    # Bücher zur Datenbank hinzufügen
    db.session.add(buch1)
    db.session.add(buch2)
    db.session.add(buch3)
    db.session.commit()
    
    print("✓ 3 Beispielbücher erfolgreich hinzugefügt!")
    print("1. Das Café am Rande der Welt")
    print("2. Die 1% Methode")
    print("3. Der Alchemist")
