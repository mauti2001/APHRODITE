# APHRODITE — Piano di migrazione a Pokémon Platinum (Nintendo DS)

## Obiettivo

La versione di riferimento di APHRODITE è Pokémon Platinum per Nintendo DS, con visuale 2D dall'alto e grafica originale in stile DS. FireRed/BPRE non è la base di destinazione.

## Stato verificato della repository

La repository contiene già documentazione, tabelle di pianificazione per 400 specie, dati e strumenti Python. Il README attuale dichiara però una base FireRed/BPRE per GBA. Di conseguenza, gli strumenti che modificano direttamente una ROM FireRed non devono essere eseguiti su una ROM Platinum.

## Regole di migrazione

1. Conservare i documenti e i dati di progettazione riutilizzabili (storia, regioni, roster, sprite originali) senza presumere che gli strumenti binari GBA siano compatibili con DS.
2. Usare una base di decompilazione/disassemblaggio specifica di Pokémon Platinum.
3. Prima di ogni modifica binaria, verificare la revisione della ROM di riferimento e la corrispondenza con la base supportata dal progetto scelto.
4. Separare gli asset originali APHRODITE dai file derivati dalla ROM originale.
5. Non inserire né distribuire ROM Nintendo protette da copyright nella repository.
6. Generare un file BPS solo dopo aver prodotto una ROM modificata valida e averla verificata in un emulatore DS. BPS è un formato patch; non è il progetto sorgente né una ROM compilata.

## Contenuti di gioco da preservare

- Nove capitali/regioni: Roma, Parigi, Tokyo, Il Cairo, Londra, Washington, Brasilia, Bangkok e Atene.
- Starter: Elettino, Lunio e Roccioso. Le linee evolutive già presenti nei dati vanno considerate proposte di progetto e controllate prima dell'integrazione.
- Pokédex pianificato: 400 specie, con sprite distinti e dati coerenti.
- Storia, personaggi, missioni, palestre e Lega devono essere adattati al formato e ai limiti tecnici di Pokémon Platinum.
- Lega finale: New York, con sede narrativa all'Empire State Building.

## Fasi tecniche

### Fase 1 — Audit
- Identificare i file specifici FireRed/BPRE e separarli dai dati generici.
- Verificare i documenti di storia, regioni, starter e roster.
- Selezionare una base Platinum compatibile e documentarne revisione e requisiti.

### Fase 2 — Progetto DS
- Definire struttura dei dati, mappe, eventi, testi, allenatori, specie e risorse grafiche per la base Platinum.
- Portare gli asset originali nei formati effettivamente richiesti dagli strumenti DS.
- Adattare o riscrivere gli strumenti: non riutilizzare script GBA senza verifica.

### Fase 3 — Prima build giocabile
- Integrare una piccola sezione iniziale completa: avvio, scelta personaggio, incontro iniziale, starter e prima area.
- Compilare e avviare la build in un emulatore Nintendo DS.
- Correggere gli errori prima di ampliare il contenuto.

### Fase 4 — Patch distribuibile
- Confrontare la build funzionante con la ROM base compatibile.
- Generare la patch BPS solo se il formato e il flusso di patch sono compatibili con il progetto finale; altrimenti scegliere un formato patch DS adatto.
- Verificare applicazione della patch, avvio e progressione iniziale.

## Stato

- [x] Repository APHRODITE esistente individuata.
- [x] Incompatibilità FireRed/GBA rispetto all'obiettivo Platinum/DS identificata.
- [ ] Base tecnica Platinum scelta e verificata.
- [ ] Pipeline DS configurata.
- [ ] Prima build APHRODITE giocabile.
- [ ] Patch finale generata e testata.

**Nota:** questo documento registra la migrazione tecnica. Non dichiara che esista già una ROM Platinum modificata o una patch BPS pronta.
