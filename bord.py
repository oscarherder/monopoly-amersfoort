import shutil

# 🎨 Helperfuncties

def t_of(vak):
    """Geeft het type van een vak terug, in kleine letters."""
    return vak.get("type", "").strip().lower()

def is_straat(vak):
    """Bepaalt of een vak een straat is (geen kans, station, belasting, etc.)."""
    return t_of(vak) not in ("start", "kans", "belasting", "jilla", "ga naar jilla", "vrij parkeren", "station")

def term_breedte():
    """Bepaalt de breedte van het terminalvenster (voor mooie uitlijning)."""
    try:
        return shutil.get_terminal_size(fallback=(100, 24)).columns
    except Exception:
        return 100


# 🏘️ Setregels (huurprijzen en bouwkosten per wijk)
SET_RULES = {
    "Liendert":       {"house_cost": 50,  "rent": [2, 10, 30, 90, 160, 250]},
    "Kruiskamp":      {"house_cost": 50,  "rent": [4, 20, 60, 180, 320, 450]},
    "Soesterkwartier":{"house_cost": 100, "rent": [6, 30, 90, 270, 400, 550]},
    "Stad":           {"house_cost": 100, "rent": [8, 40, 100, 300, 450, 600]},
    "Hooglanderveen": {"house_cost": 150, "rent": [10, 50, 150, 450, 625, 750]},
    "Hoogland":       {"house_cost": 150, "rent": [12, 60, 180, 500, 700, 900]},
    "Vathorst":       {"house_cost": 200, "rent": [14, 70, 200, 550, 750, 950]},
    "Berg":           {"house_cost": 200, "rent": [16, 80, 220, 600, 800, 1000]},
}


# 🎲 Borddefinitie (Amersfoort Edition)
bord = [
    {"naam": "Start", "type": "start"},
    {"naam": "Arendshorst", "type": "Liendert", "prijs": 60, "eigenaar": None, "huizen": 0},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "Havikshorst", "type": "Liendert", "prijs": 60, "eigenaar": None, "huizen": 0},
    {"naam": "Gemeentebelasting", "type": "belasting", "bedrag": 200},
    {"naam": "Take a Break", "type": "station", "prijs": 200, "eigenaar": None},
    {"naam": "Neptunesplein", "type": "Kruiskamp", "prijs": 100, "eigenaar": None, "huizen": 0},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "De Stier", "type": "Kruiskamp", "prijs": 100, "eigenaar": None, "huizen": 0},
    {"naam": "Euterperplein", "type": "Kruiskamp", "prijs": 120, "eigenaar": None, "huizen": 0},
    {"naam": "Niffos checken in iso", "type": "jilla"},
    {"naam": "Noorderwierweg", "type": "Soesterkwartier", "prijs": 140, "eigenaar": None, "huizen": 0},
    {"naam": "Loods", "type": "station", "prijs": 200, "eigenaar": None},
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
    {"naam": "Plug", "type": "station", "prijs": 200, "eigenaar": None},
    {"naam": "Hooglandse Dorpsfeest", "type": "Hoogland", "prijs": 260, "eigenaar": None, "huizen": 0},
    {"naam": "Populierweg", "type": "Hoogland", "prijs": 260, "eigenaar": None, "huizen": 0},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "Peut", "type": "Hoogland", "prijs": 280, "eigenaar": None, "huizen": 0},
    {"naam": "Scotoe op je hielen", "type": "ga naar jilla"},
    {"naam": "Vathorst Centrum", "type": "Vathorst", "prijs": 300, "eigenaar": None, "huizen": 0},
    {"naam": "De Brink", "type": "Vathorst", "prijs": 300, "eigenaar": None, "huizen": 0},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "Waterdorp", "type": "Vathorst", "prijs": 320, "eigenaar": None, "huizen": 0},
    {"naam": "Roots", "type": "station", "prijs": 200, "eigenaar": None},
    {"naam": "Jack's Casino", "type": "kans"},
    {"naam": "Bergpaviljoen", "type": "Berg", "prijs": 350, "eigenaar": None, "huizen": 0},
    {"naam": "Box 3", "type": "belasting", "bedrag": 150},
    {"naam": "Borneoplein", "type": "Berg", "prijs": 400, "eigenaar": None, "huizen": 0},
]


# 📍 Index van de gevangenis (Jilla)
JAIL_IDX = next(i for i, v in enumerate(bord) if t_of(v) == "jilla")


# 💰 Huurregels
def straat_huur(vak):
    """Berekent de huur voor een vak op basis van het aantal huizen."""
    if not is_straat(vak):
        return 0

    settype = vak["type"]
    regels = SET_RULES.get(settype)
    if not regels:
        basis = max(2, vak.get("prijs", 0) // 20)
        huizen = vak.get("huizen", 0)
        table = [basis, 5 * basis, 15 * basis, 45 * basis, 80 * basis, 125 * basis]
        return table[min(huizen, 5)]

    huizen = vak.get("huizen", 0)
    return regels["rent"][min(huizen, 5)]
