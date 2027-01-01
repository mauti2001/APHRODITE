#!/usr/bin/env python3
"""Apply APHRODITE's playable opening chapter to FireRed source text."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
files = {
    "lab": root / "data/maps/PalletTown_ProfessorOaksLab/text.inc",
    "town": root / "data/maps/PalletTown/text.inc",
    "route": root / "data/maps/Route1/text.inc",
    "city": root / "data/maps/ViridianCity/text.inc",
}
for path in files.values():
    if not path.is_file():
        raise SystemExit(f"Required FireRed text file missing: {path}")

def replace_label(source, label, body):
    pattern = rf"(?ms)^{re.escape(label)}::\n.*?(?=^[A-Za-z0-9_]+::|\Z)"
    updated, count = re.subn(pattern, lambda _: f"{label}::\n{body.rstrip()}\n\n", source, count=1)
    if count != 1:
        raise SystemExit(f"Could not replace expected dialogue label: {label}")
    return updated

text = {key: path.read_text() for key, path in files.items()}

changes = {
"town": {
"PalletTown_Text_OakDontGoOut": r'''
    .string "ORION: Fermati! Non attraversare\n"
    .string "l'erba alta da solo!$''',
"PalletTown_Text_OakGrassUnsafeNeedMon": r'''
    .string "ORION: Nove luci hanno attraversato\n"
    .string "il cielo durante la notte.\\p"
    .string "Le creature sentono un'energia\\n"
    .string "che non sappiamo spiegare.\\p"
    .string "Sono il Professor Orion. Vieni\\n"
    .string "al laboratorio: dobbiamo parlare!$''',
},
"lab": {
"PalletTown_ProfessorOaksLab_Text_RivalFedUpWithWaiting": r'''
    .string "{RIVAL}: Orion! Ci hai fatto\n"
    .string "aspettare abbastanza!$''',
"PalletTown_ProfessorOaksLab_Text_OakThreeMonsChooseOne": r'''
    .string "ORION: Finalmente siete qui.\\p"
    .string "Duemila anni fa, nove regni erano\\n"
    .string "protetti da nove Cristalli.\\p"
    .string "Stanotte sono apparse nove luci.\\n"
    .string "Le cronache parlano di AETHERION.\\p"
    .string "Queste tre creature vi aiuteranno\\n"
    .string "a scoprire cosa sta accadendo.\\p"
    .string "Scegli la tua compagna, {PLAYER}!$''',
"PalletTown_ProfessorOaksLab_Text_RivalNoFairWhatAboutMe": r'''
    .string "{RIVAL}: E io? Non resterò\n"
    .string "qui a guardare!$''',
"PalletTown_ProfessorOaksLab_Text_OakBePatientRival": r'''
    .string "ORION: Avrai anche tu la tua\n"
    .string "compagna. Abbi pazienza.$''',
"PalletTown_ProfessorOaksLab_Text_OakWhichOneWillYouChoose": r'''
    .string "ORION: IGNAR, MARIS e VERDOR.\\p"
    .string "Tre creature, tre destini.\\p"
    .string "Quale sarà la tua compagna?$''',
"PalletTown_ProfessorOaksLab_Text_OakChoosingCharmander": r'''
    .string "IGNAR! Il suo fuoco illuminerà\n"
    .string "il tuo cammino nei momenti bui.\\p"
    .string "Vuoi partire insieme a IGNAR?$''',
"PalletTown_ProfessorOaksLab_Text_OakChoosingSquirtle": r'''
    .string "MARIS! La sua forza scorre\n"
    .string "profonda come le acque antiche.\\p"
    .string "Vuoi partire insieme a MARIS?$''',
"PalletTown_ProfessorOaksLab_Text_OakChoosingBulbasaur": r'''
    .string "VERDOR! La sua energia è legata\n"
    .string "alla vita e alle foreste.\\p"
    .string "Vuoi partire insieme a VERDOR?$''',
"PalletTown_ProfessorOaksLab_Text_ReceivedMonFromOak": r'''
    .string "{PLAYER} ha ricevuto {STR_VAR_1}\n"
    .string "dal Professor Orion!$''',
"PalletTown_ProfessorOaksLab_Text_OakCanReachNextTownWithMon": r'''
    .string "ORION: Abbi cura della tua\n"
    .string "compagna e ascolta il suo istinto.\\p"
    .string "Le nove luci sono solo l'inizio.\\n"
    .string "La verità ti attende oltre il villaggio.$''',
},
"route": {
"Route1_Text_WorkAtPokeMartTakeSample": r'''
    .string "Benvenuto sulla Via del Primo Regno.\\p"
    .string "Nove luci sono apparse nel cielo e\\n"
    .string "il bosco sembra essere cambiato.\\p"
    .string "Il Professor Orion studia questi\\n"
    .string "fenomeni. Tieni, ti servirà!$''',
"Route1_Text_ComeSeeUsIfYouNeedPokeBalls": r'''
    .string "Ho visto una figura con una maschera\\n"
    .string "nera vicino al sentiero.\\p"
    .string "Sul mantello aveva una scritta: ZERO.$''',
"Route1_Text_RouteSign": r'''
    .string "PERCORSO DEL PRIMO REGNO\\n"
    .string "VILLAGGIO INIZIALE - ROMA$''',
},
"city": {
"ViridianCity_Text_CitySign": r'''
    .string "ROMA - PRIMO REGNO\\n"
    .string "La città delle antiche rovine$''',
"ViridianCity_Text_CanCarryMonsAnywhere": r'''
    .string "Le creature sentono i Cristalli\n"
    .string "Primordiali anche da lontano.\\p"
    .string "Da quando sono apparse le nove\\n"
    .string "luci, nessuno si sente al sicuro.$''',
"ViridianCity_Text_GymClosedWonderWhoLeaderIs": r'''
    .string "La sfida del Primo Regno è sospesa.\\p"
    .string "Un simbolo sconosciuto è apparso\\n"
    .string "vicino all'edificio. Nessuno parla.$''',
},
}

for key, labels in changes.items():
    for label, body in labels.items():
        text[key] = replace_label(text[key], label, body)

for key in ("lab", "town"):
    text[key] = text[key].replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
for key, path in files.items():
    path.write_text(text[key])

print("APHRODITE opening chapter applied: Pallet Town, lab, Route 1 and Rome/first kingdom dialogue.")
