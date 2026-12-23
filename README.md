# Agentic Coding Rules

Una base per affidare modifiche a un agente di sviluppo e verificarne il risultato. Il file [AGENTS.md](AGENTS.md) contiene le regole comuni e indirizza l’agente verso 18 guide. Ogni guida descrive quando usarla, che cosa controllare e come dimostrare il risultato.

Il manuale è in inglese per consentirne il riuso nei repository. Questa guida all’adozione è in italiano.

## Come usarlo in un altro progetto

Ogni progetto conserva la propria copia delle regole. Il clone di questa raccolta serve da sorgente per installazioni e aggiornamenti. I comandi seguenti presuppongono che `agentic-coding-rules` e `mio-progetto` siano cartelle vicine. Eseguili dalla cartella che le contiene, sostituendo `mio-progetto` con il nome effettivo.

### Prima adozione

Se hai già il clone delle regole, salta il primo comando. Se la cartella di destinazione è nuova, creala prima con `mkdir mio-progetto`.

```bash
git clone https://github.com/alexmar07/agentic-coding-rules.git
python3 agentic-coding-rules/scripts/adopt.py mio-progetto
```

Il secondo comando mostra un’anteprima. Per aggiungere i file mancanti esegui:

```bash
python3 agentic-coding-rules/scripts/adopt.py mio-progetto --apply
```

Lo [script](scripts/adopt.py) richiede Python 3.10 o successivo e copia esclusivamente `AGENTS.md`, `docs/agents/` e `docs/templates/`. Lascia invariati il README, la cronologia Git, le dipendenze e ogni file già presente. Non installa skill e non esegue commit.

| Esito | Azione |
| --- | --- |
| `WOULD ADD` | L’anteprima elenca un file che manca nel progetto |
| `ADDED` | Lo script ha creato il file |
| `KEEP` | Il contenuto coincide già |
| `REVIEW` | Il contenuto locale è diverso ed è rimasto intatto. Confronta le versioni e integra le parti utili |

### Progetto già avviato

Usa gli stessi comandi. Se `AGENTS.md` è indicato come `REVIEW`, integra nel file esistente le regole e i collegamenti pertinenti, mantenendo i comandi locali e le decisioni già approvate. Puoi chiedere all’agente:

> Confronta il nostro AGENTS.md con quello in ../agentic-coding-rules. Integra le regole mancanti e i riferimenti alle guide applicabili. Preserva architettura, comandi, tracker, etichette e documentazione di dominio esistenti. Mantieni una sola sezione Agent skills. Mostrami il diff e le eventuali incompatibilità prima del commit.

Usa il [profilo di progetto](docs/templates/project-profile.md) per annotare stack, comandi di verifica e vincoli locali. Controlla il diff e anche i file nuovi con `git status --short` prima di versionarli. Se adotti soltanto alcune guide, conserva le loro dipendenze e aggiorna i rimandi.

### Aggiornamenti successivi

Aggiorna il clone con `git -C agentic-coding-rules pull --ff-only` dalla cartella comune. Ripeti l’anteprima e confronta le voci `REVIEW`. Le copie nei progetti restano indipendenti. Anche con `--apply` le modifiche a file già presenti richiedono un’integrazione manuale.

## Skill di Matt Pocock

Le convenzioni per tracker, triage e documentazione del dominio seguono [Matt Pocock e la sua raccolta di skill](https://github.com/mattpocock/skills). Il [setup originale](https://github.com/mattpocock/skills/blob/main/skills/engineering/setup-matt-pocock-skills/SKILL.md) configura ogni progetto. Le guide di questa raccolta sono adattamenti operativi, utilizzabili anche senza il plugin.

| Documento locale | Scelta per il progetto |
| --- | --- |
| [issue-tracker.md](docs/agents/issue-tracker.md) | Dove salvare specifiche e ticket, per esempio GitHub Issues oppure file in `.scratch/` |
| [triage-labels.md](docs/agents/triage-labels.md) | Come mappare i cinque ruoli di triage sulle etichette effettive |
| [domain.md](docs/agents/domain.md) | Dove trovare glossario e decisioni architetturali |

### Installazione facoltativa con Codex CLI

Se le skill sono già disponibili, passa alla configurazione del progetto. Altrimenti, i comandi indicati da Matt Pocock per Codex sono:

```bash
codex plugin marketplace add mattpocock/skills
codex plugin add mattpocock-skills@mattpocock
```

Apri una nuova sessione di Codex nella radice di **mio-progetto**. Usa `/skills` o digita `$` per selezionare `setup-matt-pocock-skills`. Per una prima configurazione con ticket locali puoi scrivere:

> Configura questo repository con setup-matt-pocock-skills. Usa file Markdown in .scratch/ per specifiche e ticket, i cinque ruoli standard se triage è installata, GLOSSARY.md e docs/adr/ per il dominio. Mostrami prima le modifiche e conserva le nostre regole di sviluppo.

Se il progetto è già configurato, verifica le scelte esistenti. Il setup può modificare `CLAUDE.md` se presente e creare etichette remote con alcuni tracker. Controlla la destinazione prima di confermare. Per gli altri client usa le [istruzioni di Matt Pocock](https://github.com/mattpocock/skills#installation-30-second-setup). Per il flusso da specifica a revisione consulta la [guida alle skill](docs/agents/matt-pocock.md).

**Verifica senza scritture.** Chiedi all’agente «Indica le istruzioni attive, il percorso dei ticket, l’etichetta per il lavoro pronto, il glossario e il comando di test. Cita le fonti e segnala le skill disponibili senza modificare file».

## Come scegliere le guide

| Se devi cambiare… | Parti da… | Prova decisiva |
| --- | --- | --- |
| Un elenco aggiornato in tempo reale | [Frontend](docs/agents/frontend.md) | Una risposta vecchia non ripristina lo stato precedente |
| Una coda o una pipeline | [Concorrenza](docs/agents/concurrency.md) e [pipeline](docs/agents/pipelines.md) | Il vecchio worker non sovrascrive il nuovo e le dipendenze si risolvono |
| Un calcolo o un trasferimento | [Importi](docs/agents/financial-correctness.md) e [date](docs/agents/temporal-consistency.md) | Righe, totale ed esportazione coincidono nello stesso perimetro |
| Un agente che propone azioni | [Governance](docs/agents/ai-governance.md) e [valutazione](docs/agents/experiments.md) | Una proposta formalmente valida può fallire se indica la destinazione sbagliata |
| Una modifica su più moduli | [Eventi](docs/agents/domain-events.md) e [revisione](docs/agents/review.md) | Dopo un’interruzione il risultato coincide con il ricalcolo completo |

L’indice completo si trova in [AGENTS.md](AGENTS.md). I modelli disponibili coprono [profilo](docs/templates/project-profile.md), [ticket](docs/templates/issue.md), [decisione architetturale](docs/templates/adr.md) e [revisione](docs/templates/review.md).

## Esempio di richiesta

> Correggi il caso in cui una riga completata torna in corso dopo il cambio di pagina. Riproduci la sequenza con risposte controllate, verifica che il test fallisca prima della modifica e controlla anche il comportamento del polling. Riporta cosa hai eseguito e cosa resta da verificare.

## Verifica di questo repository

Dalla radice esegui entrambi i controlli con Python 3.10 o successivo. Usano la sola libreria standard.

```bash
python3 scripts/check_docs.py
python3 scripts/test_adopt.py
```

Il primo controlla l’indice delle guide, i collegamenti Markdown locali in linea e i blocchi di codice. Il secondo prova l’anteprima, l’adozione ripetuta e la conservazione dei file locali in cartelle temporanee.

Nel progetto che adotta queste regole, le prove di correttezza dipendono dai test e dalla CI del progetto stesso.
