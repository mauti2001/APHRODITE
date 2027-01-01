# APHRODITE — La leggenda dei nove regni

## Canon narrativo approvato

**Tono:** epico e misterioso.  
**Protagonista:** un ragazzo senza ricordi delle proprie origini, legato agli antichi Guardiani.  
**Finali:** tre finali multipli determinati dalle scelte del giocatore.

Questa è la base narrativa da implementare nel gioco. I nomi, le scene e i dialoghi sono materiale originale di APHRODITE.

## Prologo — I nove cristalli

Duemila anni prima, nove regni erano protetti da nove Cristalli Primordiali. I cristalli mantenevano l'equilibrio tra il mondo umano e quello delle creature. Il Guardiano AETHERION custodiva l'equilibrio, ma scomparve durante una guerra tra gli antichi Guardiani. La sua energia si divise: una parte rimase nascosta nel mondo, l'altra si legò a una stirpe di custodi.

Una profezia sopravvisse: «Quando il cielo si dividerà in nove luci, il discendente del silenzio risveglierà ciò che il mondo ha dimenticato».

## Capitolo 1 — Il ragazzo senza passato

Il protagonista vive in un piccolo villaggio con una famiglia adottiva. Da bambino era stato trovato presso un tempio distrutto; accanto a lui c'era un simbolo dorato identico a quello inciso sui Cristalli Primordiali. Non ricorda la propria infanzia.

Durante una notte di tempesta, una luce attraversa il cielo e una creatura misteriosa appare davanti a lui. La creatura pronuncia un solo nome: «AETHERION».

Il giorno seguente il protagonista incontra il Professor Orion, ricercatore di creature e civiltà antiche. Orion lo invita a partire per studiare gli strani fenomeni che stanno colpendo i regni. Il protagonista sceglie il suo primo compagno: IGNAR, MARIS oppure VERDOR.

Linee evolutive ufficiali:
- IGNAR → PYROLION → VULKARIS.
- MARIS → AQUARION → LEVIATHAN.
- VERDOR → FLORION → SILVANOX.

Ognuno possiede una Mega Evoluzione.

## Capitolo 2 — L'Ordine del Caos

Il protagonista scopre che l'Ordine del Caos sta cercando i nove cristalli per controllare l'energia primordiale. Il suo capo, noto come ZERO, sostiene che gli antichi Guardiani abbiano sottratto agli esseri umani il diritto di decidere il proprio destino.

I cinque comandanti sono:
- ARES — specialista Fuoco.
- POSEIDON — specialista Acqua.
- HADES — specialista Spettro.
- ATHENA — specialista Psico.
- KRONOS — specialista Drago.

I comandanti ricompaiono nel corso dell'avventura: non sono semplici avversari isolati, ma ostacoli collegati al piano di Zero.

## Capitolo 3 — I nove regni

Il viaggio attraversa nove regioni ispirate a capitali reali:
1. Roma — rovine antiche e foreste.
2. Parigi — grandi città e giardini.
3. Londra — castelli e brughiere.
4. Tokyo — metropoli e montagne.
5. Pechino — templi e deserti.
6. Il Cairo — piramidi e deserto.
7. New Delhi — giungle e palazzi antichi.
8. Rio de Janeiro — foreste tropicali.
9. New York — grattacieli e Lega.

Ogni regione deve avere una città principale, percorsi esplorabili, personaggi locali, missioni secondarie, una sfida principale e indizi sulla storia dei cristalli. Le regioni vanno implementate progressivamente: questa lista è la destinazione narrativa, non la dichiarazione che tutte le mappe siano già presenti nella ROM.

## Capitolo 4 — La verità dimenticata

Le visioni del protagonista rivelano una guerra antica e un bambino avvolto da luce dorata. Le iscrizioni nei templi spiegano che i suoi genitori erano gli ultimi custodi dell'equilibrio e lo affidarono a una famiglia lontana per proteggerlo.

La rivelazione centrale è che AETHERION non è semplicemente scomparso: la sua energia è stata divisa in due. Una parte è legata al protagonista, l'altra è nelle mani di Zero. I due sono legati alla stessa eredità, ma hanno scelto strade opposte.

## Capitolo 5 — La guerra dei nove regni

L'Ordine del Caos ottiene i cristalli e le regioni iniziano a subire anomalie: foreste che perdono energia, tempeste nei deserti, creature agitate e templi che si risvegliano. Il protagonista cerca di riunire i Guardiani e fermare il rituale.

Zero rivela di essere il fratello maggiore del protagonista. Entrambi discendono dagli antichi custodi. Zero vuole distruggere l'equilibrio esistente e ricostruire il mondo secondo la propria visione. Il confronto tra i fratelli porta alla scelta che determinerà il finale.

## Capitolo 6 — La Lega di New York

La Lega si trova nell'Empire State Building. La sfida finale comprende quattro membri ispirati agli dèi greci — Zeus (Elettro), Poseidon (Acqua), Hades (Spettro) e Ares (Fuoco) — e un Campione Supremo con identità e squadra distinte.

La vittoria alla Lega non conclude la storia: apre l'accesso alla parte conclusiva e ai contenuti post-game.

## Capitolo 7 — I tre finali

Le scelte compiute durante la storia determinano quale finale si sblocca.

### Finale 1 — L'Equilibrio
Il protagonista sceglie di salvare il fratello e ricostruire l'equilibrio. AETHERION ritorna, i nove regni vengono salvati e Zero rinuncia al proprio piano.

### Finale 2 — Il Dominio
Il protagonista assorbe il potere dei nove cristalli e diventa il nuovo Guardiano Supremo. Il mondo è salvo, ma il protagonista assume il peso di un potere che nessun essere umano dovrebbe controllare.

### Finale 3 — La Verità
Il protagonista scopre che AETHERION non era il vero nemico. Libera il suo potere e distrugge il sistema dei cristalli, aprendo una nuova era per gli esseri umani e le creature.

## Epilogo segreto

Completando le missioni segrete, incontrando i Guardiani e trovando le iscrizioni nascoste, si apre una decima porta. Dietro di essa si trova una creatura sconosciuta. Un'iscrizione recita: «AETHERION non era il primo. E non sarà l'ultimo».

## Regole di scrittura e implementazione

- I dialoghi in gioco devono essere brevi e adatti alle finestre di testo GBA.
- Rivelare il mistero gradualmente tramite NPC, iscrizioni, eventi e missioni, non con lunghi monologhi.
- Le scelte che influenzano i finali devono essere registrate in flag/variabili di gioco e testate dopo salvataggio e caricamento.
- Le scene principali devono essere collegate a mappe, eventi e condizioni di progressione reali.
- Non dichiarare una regione, una missione o un finale come giocabile finché non è stato implementato e verificato nella ROM.
