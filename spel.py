from speler import Speler
from leaderboard import toon_leaderboard
from kanskaarten import KansStapel
from bord import bord, JAIL_IDX
from random import randint

def maak_spelers():
    spelers = []
    aantal = int(input("Hoeveel spelers doen er mee? "))
    for i in range(aantal):
        naam = input(f"Naam van speler {i + 1}: ")
        spelers.append(Speler(naam))
    return spelers

def gooi_dobbelstenen(speler):
    input(f"\n{speler.naam} gooit (Enter)... ")
    d1, d2 = randint(1, 6), randint(1, 6)
    print(f"{speler.naam} gooit {d1} en {d2}, totaal: {d1 + d2}")
    return d1 + d2, d1 == d2


class Spel:
    def __init__(self):
        self.spelers = maak_spelers()
        self.kans_stapel = KansStapel(JAIL_IDX, bord)

    def handel_vak_actie(self, speler, vak):
        """Handelt de actie van het vak af waar de speler op komt."""
        if vak["type"] == "kans":
            self.kans_stapel.trek_kaart(speler)
        # hier kun je later ook straat, belasting, station, etc. toevoegen

    def start_spel(self):
        """Hoofdlus van het spel"""
        doorgaan = True
        while doorgaan:
            for speler in self.spelers:
                input("\nDruk op Enter voor de volgende beurt...")
                totaal, _ = gooi_dobbelstenen(speler)
                speler.positie = (speler.positie + totaal) % len(bord)
                vak = bord[speler.positie]
                print(f"{speler.naam} komt op {vak['naam']}")
                self.handel_vak_actie(speler, vak)
                toon_leaderboard(self.spelers, bord)

            # Vraag na elke ronde of ze willen doorgaan
            antwoord = input("\nWil je nog een ronde spelen? (ja/nee): ").lower().strip()
            if antwoord != "ja":
                print("\nBedankt voor het spelen!")
                doorgaan = False