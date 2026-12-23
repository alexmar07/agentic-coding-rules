# Agentic Coding Rules

Una base per affidare modifiche a un agente di sviluppo e verificarne il risultato. Il file [AGENTS.md](AGENTS.md) contiene le regole comuni e indirizza l’agente verso 17 guide. Ogni guida descrive quando usarla, che cosa controllare e come dimostrare il risultato.

Il manuale è in inglese per consentirne il riuso nei repository. Questa guida all’adozione è in italiano.

## Adozione in un progetto

1. **Parti dal progetto reale.** Se esiste già un `AGENTS.md`, confronta i due file e conserva i vincoli specifici, i comandi e le decisioni già approvate. In un progetto nuovo copia il file alla radice.
2. **Copia `docs/agents/` mantenendo i percorsi.** Puoi eliminare le guide estranee al dominio insieme alle relative righe dell’indice. Se conservi i rimandi ai modelli, copia anche `docs/templates/`.
3. **Personalizza i comandi.** Sostituisci l’ultimo paragrafo di `AGENTS.md` con i comandi effettivi di installazione, verifica, test mirati e integrazione. Usa il [profilo di progetto](docs/templates/project-profile.md) per annotare anche i servizi isolati e le operazioni che richiedono autorizzazione.
4. **Prova una modifica reale.** Chiedi all’agente di riprodurre un difetto, correggerlo e dimostrare il comportamento prima e dopo. Trasforma le garanzie ricorrenti in test eseguibili nella CI del progetto.

Nessun framework, database o sistema di ticket è obbligatorio. Un progetto piccolo può partire dal solo file principale, rimuovendo i riferimenti alle guide assenti.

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

Dalla radice esegui `python3 scripts/check_docs.py` con Python 3.10 o successivo. Lo script usa la libreria standard e controlla l’indice delle guide, i collegamenti Markdown locali in linea e le recinzioni dei blocchi di codice. Puoi usare lo stesso comando nella CI di questa raccolta.

Il controllo riguarda la struttura del manuale. Nel progetto che adotta queste regole, le prove di correttezza dipendono dai test e dalla CI del progetto stesso.
