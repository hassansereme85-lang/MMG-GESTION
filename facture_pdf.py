
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import mm

def creer_facture(client, article, quantite, prix):
    nom_fichier = "facture_MMG.pdf"

    pdf = canvas.Canvas(nom_fichier, pagesize=A4)
    largeur, hauteur = A4

    total = quantite * prix

    pdf.setFont("Helvetica-Bold", 20)
    pdf.drawString(25*mm, 270*mm, "MMG MENUISERIS MOUSSA GUINDO")

    pdf.setFont("Helvetica", 11)
    pdf.drawString(25*mm, 255*mm, "Adresse : YIRIMADIO")
    pdf.drawString(25*mm, 248*mm, "Devise : FCFA")

    pdf.line(25*mm, 240*mm, 185*mm, 240*mm)

    pdf.setFont("Helvetica-Bold", 16)
    pdf.drawString(25*mm, 225*mm, "FACTURE")

    pdf.setFont("Helvetica", 12)
    pdf.drawString(25*mm, 210*mm, "Client : " + client)
    pdf.drawString(25*mm, 195*mm, "Article : " + article)
    pdf.drawString(25*mm, 180*mm, "Quantite : " + str(quantite))
    pdf.drawString(25*mm, 165*mm, "Prix unitaire : " + str(prix) + " FCFA")

    pdf.line(25*mm, 150*mm, 185*mm, 150*mm)

    pdf.setFont("Helvetica-Bold", 17)
    pdf.drawString(25*mm, 135*mm, "TOTAL : {:,.0f} FCFA".format(total))

    pdf.save()

    print("Facture PDF creee :", nom_fichier)

creer_facture(
    "Moussa",
    "Feuille de plafond",
    2.5,
    4000
)
