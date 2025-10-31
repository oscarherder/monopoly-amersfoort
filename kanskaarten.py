from random import choice

class Kanskaart:
    def __init__(self, tekst, actie, bedrag=0, stappen=0):
        self.tekst = tekst
        self.actie = actie
        self.bedrag = bedrag
        self.stappen = stappen

class KansStapel:
    def __init__(self, jail_index, bord):
        self.jail_index = jail_index
        self.bord = bord
        self.kaarten = [
            Kanskaart("Je krijgt €200 subsidie", "geld", 200),
            Kanskaart("Je betaalt €150 boete", "geld", -150),
            Kanskaart("Je gaat direct naar Jilla", "jilla"),
            Kanskaart("Je loopt 3 vakjes vooruit", "verplaats", stappen=3),
        ]

    def trek_kaart(self, speler):
        kaart = choice(self.kaarten)
        print(f"Kanskaart: {kaart.tekst}")
        if kaart.actie == "geld":
            speler.geld += kaart.bedrag
        elif kaart.actie == "jilla":
            speler.positie, speler.jilla = self.jail_index, True
        elif kaart.actie == "verplaats":
            speler.positie = (speler.positie + kaart.stappen) % len(self.bord)
