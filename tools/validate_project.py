#!/usr/bin/env python3
"""Validate APHRODITE design CSVs; this does not build or modify a ROM."""
import csv
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))
def main():
    starters = rows(ROOT / "data/starter_roster.csv")
    expected = {"LUNÌO","LUNAVRA","NOCTILUME","ROCCIÒLO","CRAGORNO","GEMMADRAGO","ELETTINO","SAETTIX","FULGARIS"}
    missing = expected - {r["name"] for r in starters}
    if missing: raise SystemExit("Starter mancanti: " + ", ".join(sorted(missing)))
    dex = rows(ROOT / "data/pokedex_400_template.csv")
    if len(dex) != 400: raise SystemExit(f"Attesi 400 mostri, trovati {len(dex)}")
    if [r["dex_number"] for r in dex] != [f"{i:03d}" for i in range(1,401)]:
        raise SystemExit("Numerazione Pokédex non sequenziale (001-400)")
    names = [r["name"] for r in dex]
    if len(set(names)) != 400: raise SystemExit("I nomi dei 400 mostri non sono tutti unici")
    required = ("type_primary","hp","attack","defense","sp_attack","sp_defense","speed","ability_1","habitat")
    for row in dex:
        missing_fields = [key for key in required if not row.get(key)]
        if missing_fields: raise SystemExit(f"Mostro {row['dex_number']} incompleto: {', '.join(missing_fields)}")
        for stat in ("hp","attack","defense","sp_attack","sp_defense","speed"):
            if not row[stat].isdigit() or not 1 <= int(row[stat]) <= 255:
                raise SystemExit(f"Statistica non valida per {row['name']}: {stat}={row[stat]}")
        if row.get("evolution_from") and row["evolution_from"] not in set(names):
            raise SystemExit(f"Evoluzione senza specie precedente: {row['name']} -> {row['evolution_from']}")
    regions = rows(ROOT / "data/regions_template.csv")
    if len(regions) != 9: raise SystemExit(f"Attesi 9 slot regione, trovati {len(regions)}")
    print("APHRODITE: 400 schede creatura validate (nomi, tipi, statistiche, abilità, habitat ed evoluzioni).")
    print("ATTENZIONE: sono dati di progettazione; non sono ancora integrati nelle tabelle e negli sprite della ROM.")
if __name__ == "__main__":
    main()
