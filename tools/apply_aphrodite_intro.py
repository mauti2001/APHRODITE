#!/usr/bin/env python3
"""Apply APHRODITE intro text patcher (supports native Platinum message encoding).

Apply APHRODITE's Italian prologue text to the verified Platinum intro app.

This deliberately reuses the upstream Rowan intro application's existing message
IDs and control flow. It changes dialogue only; it does not claim custom scene
art, maps, music, save flags, or the complete APHRODITE game are implemented.
"""
import json
import unicodedata
from pathlib import Path

path = Path("upstream/res/text/rowan_intro.json")
data = json.loads(path.read_text(encoding="utf-8"))
messages = {item["id"]: item for item in data["messages"]}

replacements = {
    "RowanIntro_Text_HelloThere": [
        "Benvenuto nel mondo di APHRODITE!\r",
        "Nove regni custodiscono un segreto\n",
        "che attende di essere svelato.\r",
    ],
    "RowanIntro_Text_MyNameRowan": [
        "Mi chiamo Orion.\r",
        "Sono il professore che studia\n",
        "le antiche leggende dei regni.\r",
        "Oggi voglio parlarti dei nove\n",
        "Cristalli Primordiali.\r",
    ],
    "RowanIntro_Text_AdventureInfo0": [
        "Molto tempo fa, nove Cristalli\n",
        "Primordiali proteggevano nove regni.\r",
        "AETHERION, il Guardiano, vegliava\n",
        "sull'equilibrio del mondo.\r",
    ],
    "RowanIntro_Text_AdventureInfo1": [
        "Una guerra antica spezzò l'armonia.\n",
        "La luce dei cristalli si disperse\n",
        "e AETHERION scomparve.\r",
    ],
    "RowanIntro_Text_AdventureInfo2": [
        "Anni fa un bambino fu trovato\n",
        "davanti a un tempio in rovina.\r",
        "Non ricordava nulla. Sul suo corpo\n",
        "c'era il simbolo dei Cristalli.\r",
    ],
    "RowanIntro_Text_AdventureInfo3": [
        "Quella notte una creatura misteriosa\n",
        "apparve tra le luci del cielo.\r",
        "Pronunciò un solo nome: AETHERION.\r",
    ],
    "RowanIntro_Text_AdventureInfo4": [
        "Il simbolo che porti con te è\n",
        "identico a quello del tempio.\r",
    ],
    "RowanIntro_Text_AdventureInfo5": [
        "Credo che il tuo passato sia legato\n",
        "ai nove Cristalli Primordiali.\r",
        "Ma qualcuno li sta cercando...\r",
    ],
    "RowanIntro_Text_WidelyInhabited": [
        "Insieme ai tuoi compagni scoprirai\n",
        "creature e regni straordinari.\r",
    ],
    "RowanIntro_Text_LiveAlongsidePokemon": [
        "Dobbiamo proteggere i nove regni.\r",
        "Un uomo chiamato ZERO vuole\n",
        "impossessarsi di tutti i cristalli.\r",
        "Se ci riuscisse, l'equilibrio\n",
        "del mondo sarebbe in pericolo.\r",
        "Il tuo viaggio potrebbe svelare\n",
        "il mistero del tuo passato.\r",
    ],
    "RowanIntro_Text_EndDialogue": [
        "È arrivato il momento,\n",
        "{STRVAR_1 3, 0, 0}.\r",
        "Il tuo viaggio attraverso i nove\n",
        "regni di APHRODITE sta per iniziare.\r",
        "Incontrerai nuove creature,\n",
        "alleati e avversari.\r",
        "Scegli il compagno che ti guiderà\n",
        "nella tua avventura.\r",
        "Il destino dei Cristalli ti attende!\r",
    ],
}

missing = sorted(set(replacements) - set(messages))
if missing:
    raise SystemExit("Missing upstream text IDs: " + ", ".join(missing))

for message_id, lines in replacements.items():
    # The upstream Platinum message encoder uses a limited character map.
    # Convert Italian diacritics to plain ASCII before encoding.
    safe_lines = [unicodedata.normalize("NFKD", line).encode("ascii", "ignore").decode("ascii").replace("\u0027", "’") for line in lines]
    messages[message_id]["en_US"] = safe_lines

path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Patched {len(replacements)} APHRODITE dialogue entries in {path}")
