from bord import is_straat, t_of, term_breedte

def toon_leaderboard(spelers, bord):
    """Toon het leaderboard met spelersstatistieken."""
    # Hulpfuncties
    def straat_indices():
        return [i for i, v in enumerate(bord) if is_straat(v)]

    def straten_van(speler):
        return [i for i in straat_indices() if bord[i].get("eigenaar") == speler.naam]

    def huizen_van(speler):
        return sum(bord[i].get("huizen", 0) for i in straten_van(speler))

    # Sorteer spelers op bezittingen
    ranks = sorted(
        spelers,
        key=lambda s: (len(straten_van(s)), s.geld, huizen_van(s)),
        reverse=True
    )

    # Print leaderboard
    regels = ["", "🏆 LEADERBOARD", "R Naam              Straten  Geld  Huizen"]
    for r, s in enumerate(ranks, 1):
        regels.append(f"{r:<2} {s.naam:<18} {len(straten_van(s)):>3} €{s.geld:<7} {huizen_van(s):>3}")

    # Print eigendommen overzicht
    regels.append("\n🏠 EIGENDOMMEN PER SPELER")
    koopbare_indices = [i for i, v in enumerate(bord) if is_straat(v) or t_of(v) == "station"]
    
    for speler in spelers:
        bezit = {i for i in koopbare_indices if bord[i].get("eigenaar") == speler.naam}
        regels.append(f"{speler.naam}:")
        tekens = [f"[{num:02}]" if i in bezit else "[··]" 
                 for num, i in enumerate(koopbare_indices, 1)]
        # Verdeel in regels van max 15 tekens
        for i in range(0, len(tekens), 15):
            regels.append(" ".join(tekens[i:i + 15]))

    # Voeg vakkenoverzicht toe
    regels.extend([
        "",
        "-" * 60,
        "📋 VAKKENOVERZICHT (koopbare velden)"
    ])

    koopbare_vakken = [v for v in bord if is_straat(v) or t_of(v) == "station"]
    helft = (len(koopbare_vakken) + 1) // 2
    links, rechts = koopbare_vakken[:helft], koopbare_vakken[helft:]
    
    for i in range(helft):
        li = f"{i+1:>2}. {links[i]['naam']:<25}" if i < len(links) else ""
        ri = f"{i+1+helft:>2}. {rechts[i]['naam']}" if i < len(rechts) else ""
        regels.append(f"{li}{ri}")

    # Print met padding
    breedte = term_breedte()
    pad = max(0, breedte - max(len(r) for r in regels) - 2)
    for r in regels:
        print(" " * pad + r)
        
        for i in range(helft):
            li_txt = f"{i + 1:>2}. {links[i]['naam']:<25}" if i < len(links) else ""
            ri_txt = f"{i + 1 + helft:>2}. {rechts[i]['naam']}" if i + helft < len(koopbare_vakken) else ""
            regels.append(f"{li_txt} {ri_txt}")

        # print met nette uitlijning
        breedte = term_breedte()
        pad = max(0, breedte - max(len(r) for r in regels) - 2)
        for regel in regels:
            print(" " * pad + regel)
