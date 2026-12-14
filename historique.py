
import database

def afficher_historique():
    factures = database.afficher_factures()

    if not factures:
        print("Aucune facture enregistree.")
        return

    print("\n===== HISTORIQUE MMG =====")

    for facture in factures:
        numero, client, article, quantite, prix, total = facture

        print("-------------------------")
        print("Facture numero :", numero)
        print("Client :", client)
        print("Article :", article)
        print("Quantite :", quantite)
        print("Prix unitaire :", prix, "FCFA")
        print("TOTAL :", total, "FCFA")

afficher_historique()
