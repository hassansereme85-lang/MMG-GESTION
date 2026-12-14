
import sqlite3

def creer_base():
    connexion = sqlite3.connect("mmg.db")

    connexion.execute("""
        CREATE TABLE IF NOT EXISTS factures (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            client TEXT,
            article TEXT,
            quantite REAL,
            prix REAL,
            total REAL
        )
    """)

    connexion.commit()
    connexion.close()

def enregistrer(client, article, quantite, prix):
    total = quantite * prix

    connexion = sqlite3.connect("mmg.db")

    connexion.execute("""
        INSERT INTO factures
        (client, article, quantite, prix, total)
        VALUES (?, ?, ?, ?, ?)
    """, (client, article, quantite, prix, total))

    connexion.commit()
    connexion.close()

    return total

def afficher_factures():
    connexion = sqlite3.connect("mmg.db")

    factures = connexion.execute(
        "SELECT * FROM factures"
    ).fetchall()

    connexion.close()

    return factures

creer_base()
