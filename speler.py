class Speler:
    def __init__(self, naam):
        self.naam = naam
        self.positie = 0
        self.geld = 1500
        self.jilla = False
        self.dubbels = 0

    def __str__(self):
        return f"{self.naam} (€{self.geld})"


def maak_spelers():
    aantal = int(input("Aantal spelers (2-6): "))
    spelers = []
    for i in range(aantal):
        naam = input(f"Naam speler {i+1}: ")
        spelers.append(Speler(naam))
    return spelers
