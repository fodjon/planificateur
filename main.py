from datetime import datetime, timedelta
import json
import sqlite3

conn = sqlite3.connect('database.db')
cursor = conn.cursor()
cursor.execute('''CREATE TABLE IF NOT EXISTS planning (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                titre TEXT NOT NULL,
                date TEXT NOT NULL)''')
def ajouter_event(titre, date):
    cursor.execute("INSERT INTO planning (titre, date) VALUES (?,?)",(titre, date))
    conn.commit()
def trier_event():
    cursor.execute("SELECT * FROM planning ORDER BY date ")
    planning = cursor.fetchall()
    for event in planning:
        print(f"{event[1]} le {event[2]}")
def signal_event():
    planning = cursor.execute("SELECT * FROM planning").fetchall()
    for event in planning:
        now = datetime.strptime(datetime.now().strftime("%Y/%m/%d %H:%M"), "%Y/%m/%d %H:%M")
        event_date = datetime.strptime(event[2], "%Y/%m/%d %H:%M")
        date_event = event_date-now
        diff_minutes = (event_date-now).total_seconds()/60
        if diff_minutes < 0:
            print(f"{event[1]} est deja passé depuis {date_event}")
        elif diff_minutes <= 1440:
            print(f"{event[1]} est dans moins de 24h {date_event}")
        else:
            print(f"{event[1]} est à venir {date_event}")
def calcul_event():
    planning = cursor.execute("SELECT * FROM planning").fetchall()
    for event in planning:
        event_date = datetime.strptime(event[2], "%Y/%m/%d %H:%M")
        diff_date = event_date- datetime.strptime(datetime.now().strftime("%Y/%m/%d %H:%M"), "%Y/%m/%d %H:%M")
        if (diff_date.total_seconds()/60) > 0:
            print(f"{event[1]} se passe dans {diff_date}")
while True:
    while True:
        try:
            choix = int(input("Entre votre choix \n1) Ajouter un événement avec un titre, une date (ex: 25/06/2026) "
                      "et une heure (ex: 14:30) \n2) Afficher tous les événements triés du plus proche au "
                      "plus lointain \n3)Signaler les événements passés, ceux dans moins de 24h, et ceux "
                      "à venir \n4)Calculer le temps restant avant chaque événement \n5) save : "))
            if 1 <= choix <= 5:
                break
            print("Merci de choisir un chiffre entre 1 et 5.")
        except ValueError:
            print("Erreur : Tu dois entrer un nombre entier !")
    if choix == 1:
        titre = input("Entre votre titre: ")
        date = input("Entre votre date (yyyy/mm/dd h:m): ")
        while True:
            try:
                date = datetime.strptime(date, "%Y/%m/%d %H:%M")
                date = date.strftime("%Y/%m/%d %H:%M")
                break
            except ValueError:
                date = input("Entre votre date (yyyy/mm/dd h:m): ")
        print(date)
        ajouter_event(titre, date)
    elif choix == 2:
        trier_event()
    elif choix == 3:
        signal_event()
    elif choix == 4:
        calcul_event()
    elif choix == 5:
        conn.close()
        break


