from random import randint

def start_spel():
    """Eenvoudige stub-runner zodat `main.py` kan starten.
    Dit is een minimale placeholder: het simuleert beurten en stopt op 'q'.
    Vervang later door je volledige spel-implementatie indien gewenst.
    """
    print("🎲 Welkom bij Monopoly Amersfoort Edition (stub) 🎲")
    spelers = []
    try:
        aantal = int(input("Aantal spelers (1-6): ").strip())
    except Exception:
        print("Ongeldige invoer, gebruik 1 speler als default.")
        aantal = 1
    for i in range(aantal):
        naam = input(f"Naam speler {i+1}: ").strip() or f"Speler{i+1}"
        spelers.append({"naam": naam, "positie": 0, "geld": 1500})

    print(f"Start met {len(spelers)} speler(s): {', '.join(p['naam'] for p in spelers)}")

    ronde = 0
    while True:
        ronde += 1
        print(f"\n--- Ronde {ronde} ---")
        for p in spelers:
            input(f"{p['naam']} - druk Enter om te gooien (of typ q en Enter om te stoppen): ")
            d = randint(1, 6)
            p['positie'] = (p['positie'] + d) % 40
            print(f"{p['naam']} rolt {d} en gaat naar positie {p['positie']}")

        ans = input("\nWil je nog een ronde spelen? (ja/q): ").strip().lower()
        if ans in ("q", "nee", "n"):
            print("Bedankt voor het spelen — afsluiten.")
            break
from random import randint, choice
import shutil


# Helperfuncties

def t_of(vak):
    """Geeft het type van een vak terug, in kleine letters."""
    return vak.get("type", "").strip().lower()

def is_straat(vak):
    """Bepaalt of een vak een straat is."""
    return t_of(vak) not in ("start", "kans", "belasting", "jilla", "ga naar jilla", "vrij parkeren", "station")

def term_breedte():
    try:
        return shutil.get_terminal_size(fallback=(100, 24)).columns
    except Exception:
        return 100


# Borddefinitie + Monopoly-setregels

# Kleursetnamen worden bepaald door het veld "type" (zoals "Liendert", "Kruiskamp", etc.)
# Voor elke set definiëren we: huizenprijs en huurstructuur per aantal huizen.
# Huurstructuur: [huur_0_huis, 1_huis, 2_huizen, 3_huizen, 4_huizen, hotel]
SET_RULES = {
    "Liendert":       {"house_cost": 50,  "rent": [2, 10, 30, 90, 160, 250]},
    "Kruiskamp":      {"house_cost": 50,  "rent": [4, 20, 60, 180, 320, 450]},
    "Soesterkwartier":{"house_cost": 100, "rent": [6, 30, 90, 270, 400, 550]},
    "Stad":           {"house_cost": 100, "rent": [8, 40, 100, 300, 450, 600]},
    "Hooglanderveen": {"house_cost": 150, "rent": [10, 50, 150, 450, 625, 750]},
    "Hoogland":       {"house_cost": 150, "rent": [12, 60, 180, 500, 700, 900]},
    "Vathorst":       {"house_cost": 200, "rent": [14, 70, 200, 550, 750, 950]},
    "Berg":           {"house_cost": 200, "rent": [16, 80, 220, 600, 800, 1000]},
    # Voeg extra settypen toe als je het bord uitbreidt
}

# Spelbord (afgekort uit je bestand; voeg indien nodig velden toe aan het eind)
bord = [
    {"naam": "Start", "type": "start"},  # startpunt
    {"naam": "Arendshorst", "type": "Liendert", "prijs": 60, "eigenaar": None, "huizen": 0},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "Havikshorst", "type": "Liendert", "prijs": 60, "eigenaar": None, "huizen": 0},
    {"naam": "Groep Marokkanen", "type": "belasting", "bedrag": 200},
    {"naam": "Take a Break", "type": "station", "prijs": 200, "eigenaar": None, "huizen": 0},
    {"naam": "Neptunesplein", "type": "Kruiskamp", "prijs": 100, "eigenaar": None, "huizen": 0},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "De Stier", "type": "Kruiskamp", "prijs": 100, "eigenaar": None, "huizen": 0},
    {"naam": "Euterperplein", "type": "Kruiskamp", "prijs": 120, "eigenaar": None, "huizen": 0},
    {"naam": "Niffos checken in iso", "type": "jilla"},
    {"naam": "Noorderwierweg", "type": "Soesterkwartier", "prijs": 140, "eigenaar": None, "huizen": 0},
    {"naam": "Loods", "type": "station", "prijs": 200, "eigenaar": None, "huizen": 0},
    {"naam": "Bloemenbuurt", "type": "Soesterkwartier", "prijs": 140, "eigenaar": None, "huizen": 0},
    {"naam": "De Isselt", "type": "Soesterkwartier", "prijs": 170, "eigenaar": None, "huizen": 0},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "Lievevrouweplein", "type": "Stad", "prijs": 180, "eigenaar": None, "huizen": 0},
    {"naam": "Verkeersboete", "type": "belasting", "bedrag": 100},
    {"naam": "Groen Markt", "type": "Stad", "prijs": 200, "eigenaar": None, "huizen": 0},
    {"naam": "Midland", "type": "vrij parkeren"},
    {"naam": "Kinderboerderij", "type": "Hooglanderveen", "prijs": 220, "eigenaar": None, "huizen": 0},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "St. Joseph kerk", "type": "Hooglanderveen", "prijs": 220, "eigenaar": None, "huizen": 0},
    {"naam": "Zandhuisje", "type": "Hooglanderveen", "prijs": 240, "eigenaar": None, "huizen": 0},
    {"naam": "Plug", "type": "station", "prijs": 200, "eigenaar": None, "huizen": 0},
    {"naam": "Hooglandse Dorpsfeest", "type": "Hoogland", "prijs": 260, "eigenaar": None, "huizen": 0},
    {"naam": "Populierweg", "type": "Hoogland", "prijs": 260, "eigenaar": None, "huizen": 0},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "Peut", "type": "Hoogland", "prijs": 280, "eigenaar": None, "huizen": 0},
    {"naam": "Scotoe op je hielen", "type": "ga naar jilla"},
    {"naam": "Vathorst Centrum", "type": "Vathorst", "prijs": 300, "eigenaar": None, "huizen": 0},
    {"naam": "De Brink", "type": "Vathorst", "prijs": 300, "eigenaar": None, "huizen": 0},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "Waterdorp", "type": "Vathorst", "prijs": 320, "eigenaar": None, "huizen": 0},
    {"naam": "Roots", "type": "station", "prijs": 200, "eigenaar": None, "huizen": 0},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "Bergpaviljoen", "type": "Berg", "prijs": 350, "eigenaar": None, "huizen": 0},
    {"naam": "Box 3", "type": "belasting", "bedrag": 150},
    {"naam": "Borneoplein", "type": "Berg", "prijs": 400, "eigenaar": None, "huizen": 0},
]

JAIL_IDX = next(i for i, v in enumerate(bord) if t_of(v) == "jilla")


# Set-helpers (complete set, even-build)

def set_indices_for_type(settype):
    return [i for i, v in enumerate(bord) if is_straat(v) and v["type"] == settype]

def speler_heeft_set(speler, settype):
    idxs = set_indices_for_type(settype)
    if not idxs:
        return False
    return all(bord[i].get("eigenaar") == speler["naam"] for i in idxs)

def mag_gelijkmatig_bouwen(speler, settype, doel_idx):
    """Monopoly: je moet gelijkmatig bouwen binnen de set (verschil max 1)."""
    idxs = set_indices_for_type(settype)
    standen = [bord[i].get("huizen", 0) for i in idxs]
    # Als hotel (5e) bouwen: toegestaan alleen als deze straat 4 heeft en allemaal >=4
    if bord[doel_idx]["huizen"] == 4:
        return all(h >= 4 for h in standen)
    # Anders: bouw 1 op doel, check dat geen gat > 1 ontstaat
    doel_na = bord[doel_idx]["huizen"] + 1
    hypothetisch = []
    for i, h in zip(idxs, standen):
        hypothetisch.append(doel_na if i == doel_idx else h)
    return max(hypothetisch) - min(hypothetisch) <= 1

def totale_huiskosten(settype, aantal_huizen):
    return SET_RULES[settype]["house_cost"] * aantal_huizen

def straat_huur(vak):
    """Huur volgens SET_RULES per type en aantal huizen; hotel = 5."""
    if not is_straat(vak):
        return 0
    settype = vak["type"]
    regels = SET_RULES.get(settype)
    if not regels:
        # fallback simpel model
        basis = max(2, vak.get("prijs", 0) // 20)
        huizen = vak.get("huizen", 0)
        table = [basis, 5*basis, 15*basis, 45*basis, 80*basis, 125*basis]
        return table[min(huizen, 5)]
    huizen = vak.get("huizen", 0)
    return regels["rent"][min(huizen, 5)]


# Speler- en kansfuncties

def maak_spelers():
    aantal = int(input("Aantal spelers (2-6): "))
    return [{
        "naam": input(f"Naam speler {i+1}: "),
        "positie": 0,
        "geld": 1500,
        "jilla": False,
        "dubbels": 0
    } for i in range(aantal)]

def kans(speler):
    kaarten = [
        {"tekst": "Je krijgt €200 subsidie", "actie": "geld", "bedrag": 200},
        {"tekst": "Je betaalt €150 boete", "actie": "geld", "bedrag": -150},
        {"tekst": "Je gaat direct naar Jilla", "actie": "jilla"},
        {"tekst": "Je loopt 3 vakjes vooruit", "actie": "verplaats", "stappen": 3},
    ]
    kaart = choice(kaarten)
    print(f"Kanskaart: {kaart['tekst']}")
    if kaart["actie"] == "geld":
        speler["geld"] += kaart["bedrag"]
    elif kaart["actie"] == "jilla":
        speler["positie"], speler["jilla"] = JAIL_IDX, True
    elif kaart["actie"] == "verplaats":
        speler["positie"] = (speler["positie"] + kaart["stappen"]) % len(bord)


# Kern van de spelwerking

def gooi_dobbelstenen(speler):
    input(f"\n{speler['naam']} gooit (Enter)... ")
    d1, d2 = randint(1, 6), randint(1, 6)
    print(f"{speler['naam']} gooit {d1} en {d2}, totaal: {d1 + d2}")
    return d1 + d2, d1 == d2

def verplaats_speler(speler, stappen, bord):
    oud, nieuw = speler["positie"], (speler["positie"] + stappen) % len(bord)
    if oud + stappen >= len(bord):
        speler["geld"] += 200
        print(f"{speler['naam']} ontvangt €200 bij Start. Saldo: €{speler['geld']}")
    speler["positie"] = nieuw
    vak = bord[nieuw]
    print(f"{speler['naam']} komt op {vak['naam']}")
    return vak

def betaal(speler, bedrag):
    speler["geld"] += bedrag
    print(f"{speler['naam']} saldo: €{speler['geld']}")
    if speler["geld"] <= 0:
        print(f"{speler['naam']} is blut. Game over.")
        exit()

def reken_huur(speler, vak, spelers):
    if t_of(vak) == "station":
        huur = 50  # simpel stationmodel
    else:
        huur = straat_huur(vak)
    betaal(speler, -huur)
    eigenaar = vak.get("eigenaar")
    for p in spelers:
        if p["naam"] == eigenaar:
            p["geld"] += huur
            break
    print(f"{speler['naam']} betaalt €{huur} huur aan {eigenaar}.")

def probeer_kopen(speler, vak):
    eigenaar, prijs = vak.get("eigenaar"), vak.get("prijs", 0)
    if eigenaar is None and prijs > 0 and speler["geld"] >= prijs:
        koop = input(f"Wil je {vak['naam']} kopen voor €{prijs}? (ja/nee): ").strip().lower()
        if koop == "ja":
            vak["eigenaar"] = speler["naam"]
            betaal(speler, -prijs)
            return True
    return False


# Bouwen volgens Monopoly-regels
def prompt_bouwen_op_set(speler, settype):
    if settype not in SET_RULES:
        return
    if not speler_heeft_set(speler, settype):
        return
    idxs = set_indices_for_type(settype)
    house_cost = SET_RULES[settype]["house_cost"]

    print(f"\nVolledige set '{settype}' in bezit door {speler['naam']}. Huisprijs per stuk: €{house_cost}")
    antw = input("Wil je huizen/hotel bouwen? (ja/nee): ").strip().lower()
    if antw != "ja":
        return

    # Toon situatie
    for i in idxs:
        v = bord[i]
        print(f"- {v['naam']}: {v.get('huizen',0)} huizen")

    # Max bouwbare tokens tot alle op 4, daarna hotels (5)
    # Vraag aantal tokens om te plaatsen (verdeelt gelijkmatig)
    try:
        max_tokens = 0
        standen = [bord[i].get("huizen",0) for i in idxs]
        # Eerst tot iedereen 4
        while True:
            if all(h >= 4 for h in standen):
                #Vanaf hier hotels, tot 5
                if all(h == 5 for h in standen):
                    break
                # maximaal zoveel hotels als straten nog <5
                max_tokens += sum(1 for h in standen if h < 5)
                break
            # anders nog een egalisatieronde (1 per straat die nog niet minimaal is)
            laagste = min(standen)
            # je mag 1 per straat toevoegen op de laagste
            k = sum(1 for h in standen if h == laagste)
            max_tokens += k
            # simuleer ronde
            standen = [h+1 if h == laagste else h for h in standen]

        if max_tokens == 0:
            print("Er kan niets meer gebouwd worden op deze set.")
            return

        mogelijk_max = min(max_tokens, speler["geld"] // house_cost)
        if mogelijk_max <= 0:
            print("Onvoldoende geld om te bouwen.")
            return

        n = int(input(f"Hoeveel bouwen? (1-{mogelijk_max}): ").strip())
        if n < 1 or n > mogelijk_max:
            print("Aantal buiten bereik. Geannuleerd.")
            return
    except Exception:
        print("Ongeldige invoer. Geannuleerd.")
        return

    # Uitvoeren: verdeel n tokens gelijkmatig, telkens toevoegen op de laagste geldige straat
    for _ in range(n):
        # Kies onder de set een straat waar bouwen is toegestaan en die de minimale stand heeft binnen de set
        idxs_sorted = sorted(idxs, key=lambda i: (bord[i]["huizen"], bord[i]["naam"]))
        geplaatst = False
        for i in idxs_sorted:
            v = bord[i]
            if v["huizen"] >= 5:
                continue
            if not mag_gelijkmatig_bouwen(speler, settype, i):
                continue
            # Betaal en bouw
            v["huizen"] += 1
            betaal(speler, -house_cost)
            label = "hotel" if v["huizen"] == 5 else "huis"
            print(f"Gebouwd op {v['naam']}: nu {v['huizen']} ({label}).")
            geplaatst = True
            break
        if not geplaatst:
            print("Stoppen: verder bouwen is niet toegestaan volgens gelijkmatig-bouwen regel.")
            break

def handel_vak(speler, vak, spelers):
    soort = t_of(vak)
    if soort == "belasting":
        betaal(speler, -vak.get("bedrag", 0))
    elif soort == "ga naar jilla":
        speler["positie"], speler["jilla"] = JAIL_IDX, True
        print(f"{speler['naam']} gaat naar jilla.")
    elif soort == "jilla":
        print("Op bezoek in jilla.")
    elif soort == "kans":
        kans(speler)
    elif soort == "station":
        if not probeer_kopen(speler, vak):
            eigenaar = vak.get("eigenaar")
            if eigenaar and eigenaar != speler["naam"]:
                reken_huur(speler, vak, spelers)
    elif is_straat(vak):
        eigenaar = vak.get("eigenaar")
        if eigenaar is None:
            gekocht = probeer_kopen(speler, vak)
            if gekocht:
                # Als door deze koop de set compleet is, prompt om te bouwen
                settype = vak["type"]
                if speler_heeft_set(speler, settype):
                    prompt_bouwen_op_set(speler, settype)
        elif eigenaar == speler["naam"]:
            # Je staat op eigen straat; indien volledige set reeds in bezit, bieden om te bouwen
            settype = vak["type"]
            if speler_heeft_set(speler, settype):
                prompt_bouwen_op_set(speler, settype)
        else:
            reken_huur(speler, vak, spelers)

def toon_bordpositie(speler, bord):
    """Toont een eenvoudige visuele weergave van het bord en waar de speler zich bevindt."""
    print("\n📍 Huidige bordpositie:")
    for i, vak in enumerate(bord):
        if i == speler["positie"]:
            print(f"[{vak['naam'].upper()} 🧍‍♂️]", end=" ")
        else:
            print(f"[{vak['naam']}]", end=" ")
    print("\n")


def speel_beurt(speler, spelers):
    if speler["jilla"]:
        print(f"{speler['naam']} zit in jilla en slaat deze beurt over.")
        speler["jilla"], speler["dubbels"] = False, 0
        return

    speler["dubbels"], extra = 0, True
    while extra:
        totaal, dubbel = gooi_dobbelstenen(speler)
        if dubbel:
            speler["dubbels"] += 1
            if speler["dubbels"] == 3:
                speler["positie"], speler["jilla"] = JAIL_IDX, True
                print("3x dubbel: direct naar jilla.")
                break
        else:
            extra = False

        vak = verplaats_speler(speler, totaal, bord)
        handel_vak(speler, vak, spelers)
        if speler["jilla"]:
            break
        toon_bordpositie(speler, bord)



# Leaderboard en overzichten
def straat_indices_bord(b):
    return [i for i, v in enumerate(b) if is_straat(v)]

def straten_van(speler, b):
    return [i for i in straat_indices_bord(b) if b[i].get("eigenaar") == speler["naam"]]

def huizen_van(speler, b):
    return sum(b[i].get("huizen", 0) for i in straten_van(speler, b))

def sorteer_spelers(spelers, b):
    return sorted(spelers, key=lambda s: (len(straten_van(s, b)), s["geld"], huizen_van(s, b)), reverse=True)

def bouw_eigendom_blokken(spelers, b, per_rij=15):
    regels = ["", "EIGENDOM PER SPELER"]

    # Alleen straten en stations tellen mee
    koopbare_indices = [i for i, v in enumerate(b) if is_straat(v) or t_of(v) == "station"]

    for s in spelers:
        bezit = set(i for i in koopbare_indices if b[i].get("eigenaar") == s["naam"])
        regels.append(f"{s['naam']}:")
        tekens = []
        for num, i in enumerate(koopbare_indices, 1):
            tekens.append(f"[{num:02}]" if i in bezit else "[··]")
        for i in range(0, len(tekens), per_rij):
            regels.append(" ".join(tekens[i:i+per_rij]))
    return regels


def toon_leaderboard(spelers, b):
    ranks = sorteer_spelers(spelers, b)
    regels = ["", "LEADERBOARD", "R Naam Straten Geld Huizen"]
    for r, s in enumerate(ranks, 1):
        regels.append(f"{r:<2} {s['naam']:<18} {len(straten_van(s,b)):>3} €{s['geld']:<7} {huizen_van(s,b):>3}")
    regels += bouw_eigendom_blokken(spelers, b)
    regels.append("")
    regels.append("-" * 50)
    regels.append("VAKKENOVERZICHT (koopbare velden)")

    # Alleen straten en stations
    koopbare_vakken = [v for v in b if is_straat(v) or t_of(v) == "station"]
    helft = (len(koopbare_vakken) + 1) // 2
    links = koopbare_vakken[:helft]
    rechts = koopbare_vakken[helft:]
    for i in range(helft):
        li_txt = f"{i+1:>2}. {links[i]['naam']:<25}" if i < len(links) else ""
        ri_txt = f"{i+1+helft:>2}. {rechts[i]['naam']}" if i+helft < len(koopbare_vakken) else ""
        regels.append(f"{li_txt} {ri_txt}")

    breedte = term_breedte()
    pad = max(0, breedte - max(len(r) for r in regels) - 2)
    for r in regels:
        print(" " * pad + r)


# Start spel

def start_spel():
    spelers = maak_spelers()
    while True:
        for s in spelers:
            speel_beurt(s, spelers)
            toon_leaderboard(spelers, bord)

if __name__ == "__main__":
    start_spel()