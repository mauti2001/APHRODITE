# APHRODITE — Intro sequence (Nintendo DS)

## Flow
1. The title screen displays APHRODITE and the prompt “PREMI START”.
2. Pressing START begins the prologue. The title screen must not immediately skip to gameplay.
3. The prologue uses short text boxes and simple scene changes: night sky, ruined temple, the protagonist's village, then Professor Orion's laboratory.
4. After the final dialogue, fade to the player setup / first playable scene. The player can then move and begin the adventure.

## Scene 1 — The legend
**Visual:** black screen; nine points of light appear and form a circle.

**Narrator:** “Molto tempo fa, nove Cristalli Primordiali proteggevano nove regni. La loro luce manteneva l'equilibrio tra il mondo degli uomini e quello delle creature.”

**Narrator:** “AETHERION, il Guardiano dell'Equilibrio, vegliava sui cristalli. Ma una guerra antica spezzò quell'armonia... e il suo potere scomparve.”

**Visual:** the nine lights flare; one golden spark falls toward a ruined temple.

**Narrator:** “Da allora, una profezia attende di compiersi.”

## Scene 2 — The child
**Visual:** a ruined temple in a storm; a small child is found beside a golden symbol. Fade to a quiet village many years later.

**Narrator:** “Molti anni fa, un bambino fu trovato davanti a un tempio distrutto. Non ricordava nulla. Accanto a lui c'era un simbolo identico a quello dei Cristalli.”

**Narrator:** “Una famiglia lo accolse e gli diede una casa. Ma il suo passato rimase un mistero.”

## Scene 3 — The omen
**Visual:** night over the village. A strange light crosses the sky. A mysterious creature appears briefly; do not reveal its identity fully.

**Creature:** “A... ETHERION...”

**Narrator:** “Quella notte, il nome dimenticato tornò a farsi sentire.”

## Scene 4 — Professor Orion
**Visual:** morning; Professor Orion's laboratory. Orion shows an old map marked with nine symbols.

**Professor Orion:** “Questi segni indicano i nove Cristalli Primordiali. Da qualche tempo, in ogni regno si verificano fenomeni inspiegabili.”

**Professor Orion:** “Qualcuno li sta cercando. Se i cristalli venissero riuniti con l'intento sbagliato, l'equilibrio del mondo potrebbe crollare.”

**Protagonista:** “E cosa c'entro io?”

**Professor Orion:** “Il simbolo che porti con te è identico a quello inciso nel tempio. Credo che il tuo passato sia legato a questa storia.”

## Scene 5 — The threat
**Visual:** brief cut to a shadowed figure watching a glowing crystal. Keep the face hidden.

**ZERO:** “I nove cristalli saranno miei. Il mondo non resterà prigioniero dell'equilibrio imposto dagli antichi.”

**Visual:** cut back to Orion; he closes the map.

**Professor Orion:** “Non sappiamo chi sia, ma dobbiamo fermarlo prima che trovi tutti i cristalli.”

## Scene 6 — The beginning
**Professor Orion:** “Il viaggio sarà lungo. Incontrerai nuove creature, stringerai alleanze e visiterai regni molto diversi. Ma prima devi scegliere il compagno che ti accompagnerà.”

**Visual:** transition to the first playable scene / companion selection. The starter selection itself is implemented separately and must use the current approved starter roster.

**Narrator:** “Il mistero dei nove cristalli sta per riemergere. E il viaggio di APHRODITE comincia qui.”

## Implementation requirements
- START triggers this sequence once for a new game; saved games continue through the normal Continue flow.
- Provide a skip option after the opening title card (e.g. B) only if the player has already viewed the prologue once; store a persistent seen-intro flag.
- Text must be divided into short DS dialogue boxes; no wall-of-text screens.
- Use fades and static scene backgrounds if animation is not yet available.
- The mysterious creature and ZERO remain visually unrevealed in the intro.
- The sequence ends at the actual first playable scene. Do not show “game started” until player control is enabled.
- All text and event commands here are an implementation script specification. It is not yet wired into the ROM.
