#!/usr/bin/env python3
"""Apply the first playable APHRODITE story scene to the FireRed source tree."""
from pathlib import Path
import re
import sys

root = Path(sys.argv[1] if len(sys.argv) > 1 else ".")
lab_text = root / "data/maps/PalletTown_ProfessorOaksLab/text.inc"
town_text = root / "data/maps/PalletTown/text.inc"
route_text = root / "data/maps/Route1/text.inc"
viridian_text = root / "data/maps/ViridianCity/text.inc"

for path in (lab_text, town_text, route_text, viridian_text):
    if not path.is_file():
        raise SystemExit(f"Required FireRed text file missing: {path}")

def replace_label(source: str, label: str, body: str) -> str:
    pattern = rf"(?ms)^{re.escape(label)}::\n.*?(?=^[A-Za-z0-9_]+::|\Z)"
    updated, count = re.subn(pattern, lambda _match: f"{label}::\n{body.rstrip()}\n\n", source, count=1)
    if count != 1:
        raise SystemExit(f"Could not replace expected dialogue label: {label}")
    return updated

lab = lab_text.read_text()
town = town_text.read_text()
route = route_text.read_text()
viridian = viridian_text.read_text()

# First encounter in the tall grass: introduce the strange lights and Orion's research.
town = replace_label(town, "PalletTown_Text_OakDontGoOut", r'''
    .string "ORION: Fermati! Non attraversare\n"
    .string "l'erba alta da solo!$"''')
town = replace_label(town, "PalletTown_Text_OakGrassUnsafeNeedMon", r'''
    .string "ORION: Negli ultimi giorni nove\n"
    .string "luci attraversano il cielo.\p"
    .string "Le creature stanno reagendo a\n"
    .string "un'energia che non riconosco.\p"
    .string "Sono il Professor Orion. Vieni\n"
    .string "al laboratorio: devo parlarti.$"''')

# Replace the opening starter scene with the APHRODITE mystery and the official starters.
lab = replace_label(lab, "PalletTown_ProfessorOaksLab_Text_RivalFedUpWithWaiting", r'''
    .string "{RIVAL}: Orion! Ci hai fatto\n"
    .string "aspettare abbastanza!$"''')
lab = replace_label(lab, "PalletTown_ProfessorOaksLab_Text_OakThreeMonsChooseOne", r'''
    .string "ORION: Finalmente siete qui.\p"
    .string "Questa notte nove luci sono\n"
    .string "apparse sopra i nove regni.\p"
    .string "Le antiche cronache le chiamano\n"
    .string "i segni dei Cristalli Primordiali.\p"
    .string "Queste tre creature saranno\n"
    .string "le vostre compagne di viaggio.\p"
    .string "Scegline una, {PLAYER}. Il tuo\n"
    .string "viaggio comincia oggi!$"''')
lab = replace_label(lab, "PalletTown_ProfessorOaksLab_Text_RivalNoFairWhatAboutMe", r'''
    .string "{RIVAL}: E io? Non resterò\n"
    .string "qui a guardare!$"''')
lab = replace_label(lab, "PalletTown_ProfessorOaksLab_Text_OakBePatientRival", r'''
    .string "ORION: Avrai anche tu la tua\n"
    .string "compagna. Abbi pazienza.$"''')
lab = replace_label(lab, "PalletTown_ProfessorOaksLab_Text_OakWhichOneWillYouChoose", r'''
    .string "ORION: Tre creature, tre strade.\p"
    .string "IGNAR, MARIS e VERDOR.\p"
    .string "Quale sarà la tua compagna?$"''')
lab = replace_label(lab, "PalletTown_ProfessorOaksLab_Text_OakChoosingCharmander", r'''
    .string "IGNAR! Una scelta coraggiosa.\p"
    .string "Il suo fuoco illuminerà il tuo\n"
    .string "cammino nei momenti più bui.\p"
    .string "Vuoi partire insieme a IGNAR?$"''')
lab = replace_label(lab, "PalletTown_ProfessorOaksLab_Text_OakChoosingSquirtle", r'''
    .string "MARIS! Una scelta saggia.\p"
    .string "La sua forza scorre profonda\n"
    .string "come le acque più antiche.\p"
    .string "Vuoi partire insieme a MARIS?$"''')
lab = replace_label(lab, "PalletTown_ProfessorOaksLab_Text_OakChoosingBulbasaur", r'''
    .string "VERDOR! Una scelta speciale.\p"
    .string "La sua energia è legata alla\n"
    .string "vita e alle foreste dei regni.\p"
    .string "Vuoi partire insieme a VERDOR?$"''')
lab = replace_label(lab, "PalletTown_ProfessorOaksLab_Text_ReceivedMonFromOak", r'''
    .string "{PLAYER} ha ricevuto {STR_VAR_1}\n"
    .string "dal Professor Orion!$"''')
lab = replace_label(lab, "PalletTown_ProfessorOaksLab_Text_OakCanReachNextTownWithMon", r'''
    .string "ORION: Abbi cura della tua\n"
    .string "compagna e ascolta il suo istinto.\p"
    .string "Le nove luci sono solo l'inizio.\n"
    .string "La verità ti attende oltre il villaggio.$"''')


# Extend the opening chapter beyond the lab: Route 1 and the first city now
# introduce the nine kingdoms, the first crystal and the Chaos Order.
route = replace_label(route, "Route1_Text_WorkAtPokeMartTakeSample", r'''
    .string "Benvenuto sulla Via del Primo Regno.\p"
    .string "Da quando nove luci sono apparse\n"
    .string "nel cielo, il bosco e cambiato.\p"
    .string "Il Professor Orion cerca qualcuno\n"
    .string "che sappia interpretare i segni.\p"
    .string "Tieni: questa pozione ti servira!
lab = lab.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
town = town.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
lab_text.write_text(lab)
town_text.write_text(town)
route_text.write_text(route)
viridian_text.write_text(viridian)
print("APHRODITE opening chapter, Route 1 and first kingdom dialogue applied.")
'')
route = replace_label(route, "Route1_Text_ComeSeeUsIfYouNeedPokeBalls", r'''
    .string "Si dice che una maschera nera\n"
    .string "sia stata vista vicino al bosco.\p"
    .string "Portava inciso un simbolo: ZERO.
lab = lab.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
town = town.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
lab_text.write_text(lab)
town_text.write_text(town)
print("APHRODITE opening story scene and starter dialogue applied.")
'')
route = replace_label(route, "Route1_Text_RouteSign", r'''
    .string "PERCORSO DEL PRIMO REGNO\n"
    .string "VILLAGGIO INIZIALE - ROMA
lab = lab.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
town = town.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
lab_text.write_text(lab)
town_text.write_text(town)
print("APHRODITE opening story scene and starter dialogue applied.")
'')
viridian = replace_label(viridian, "ViridianCity_Text_CitySign", r'''
    .string "ROMA - PRIMO REGNO\n"
    .string "La citta delle antiche rovine
lab = lab.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
town = town.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
lab_text.write_text(lab)
town_text.write_text(town)
print("APHRODITE opening story scene and starter dialogue applied.")
'')
viridian = replace_label(viridian, "ViridianCity_Text_CanCarryMonsAnywhere", r'''
    .string "Le creature sentono i Cristalli\n"
    .string "Primordiali anche da lontano.\p"
    .string "Da quando sono apparse le nove\n"
    .string "luci, nessuno si sente al sicuro.
lab = lab.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
town = town.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
lab_text.write_text(lab)
town_text.write_text(town)
print("APHRODITE opening story scene and starter dialogue applied.")
'')
viridian = replace_label(viridian, "ViridianCity_Text_GymClosedWonderWhoLeaderIs", r'''
    .string "La sfida del Primo Regno e\n"
    .string "sospesa per ordine delle autorita.\p"
    .string "Qualcuno ha trovato un simbolo\n"
    .string "misterioso vicino all'edificio.
lab = lab.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
town = town.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
lab_text.write_text(lab)
town_text.write_text(town)
print("APHRODITE opening story scene and starter dialogue applied.")
'')

# Change visible professor references in these map text files only.
lab = lab.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
town = town.replace("OAK:", "ORION:").replace("PROF. OAK", "PROFESSOR ORION")
lab_text.write_text(lab)
town_text.write_text(town)
print("APHRODITE opening story scene and starter dialogue applied.")
