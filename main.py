
from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.label import Label
from kivy.uix.button import Button
from kivy.uix.textinput import TextInput
import database

class MMGApp(App):

    def build(self):
        layout = BoxLayout(
            orientation="vertical",
            padding=20,
            spacing=10
        )

        layout.add_widget(Label(
            text="MMG GESTION & FACTURATION",
            font_size=22
        ))

        self.client = TextInput(
            hint_text="Nom du client",
            multiline=False
        )

        self.article = TextInput(
            hint_text="Designation de l'article",
            multiline=False
        )

        self.quantite = TextInput(
            hint_text="Quantite",
            multiline=False
        )

        self.prix = TextInput(
            hint_text="Prix unitaire FCFA",
            multiline=False
        )

        self.resultat = Label(text="Total : 0 FCFA")

        bouton = Button(text="ENREGISTRER LA FACTURE")
        bouton.bind(on_press=self.enregistrer)

        for element in [
            self.client,
            self.article,
            self.quantite,
            self.prix,
            bouton,
            self.resultat
        ]:
            layout.add_widget(element)

        return layout

    def enregistrer(self, instance):
        try:
            client = self.client.text.strip()
            article = self.article.text.strip()
            quantite = float(self.quantite.text.replace(",", "."))
            prix = float(self.prix.text.replace(" ", ""))

            if not client or not article or quantite <= 0 or prix < 0:
                raise ValueError

            total = database.enregistrer(
                client, article, quantite, prix
            )

            self.resultat.text = (
                f"FACTURE ENREGISTREE !\n"
                f"TOTAL : {total:,.0f} FCFA"
            )

        except ValueError:
            self.resultat.text = "Verifie les informations saisies"

MMGApp().run()

