#!/usr/bin/env python3
"""Validate APHRODITE planning CSVs; this does not build a ROM."""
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
    if len(dex) != 400: raise SystemExit(f"Attesi 400 slot Pokédex, trovati {len(dex)}")
    if [r["dex_number"] for r in dex] != [f"{i:03d}" for i in range(1,401)]:
        raise SystemExit("Numerazione Pokédex non sequenziale (001-400)")
    regions = rows(ROOT / "data/regions_template.csv")
    if len(regions) != 9: raise SystemExit(f"Attesi 9 slot regione, trovati {len(regions)}")
    print("Validazione dei dati di progetto APHRODITE completata.")
    print("Controllati solo i file di pianificazione: nessuna ROM è stata compilata.")
if __name__ == "__main__": main()
