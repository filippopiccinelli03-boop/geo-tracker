# GEO Tracker — visibilità di un brand nelle risposte di un chatbot

Progetto per l'esame di **Data Mining and Text Analytics** (IULM, A.A. 2026-2027).

Sempre più persone fanno domande a un chatbot invece che a Google. La **Generative Engine Optimization (GEO)** studia come un brand compare in quelle risposte. Questo programma:

1. fa le stesse domande a un chatbot (Google Gemini) **più volte**, perché un LLM non risponde mai in modo identico;
2. salva tutte le risposte in un file CSV;
3. cerca nel testo i nomi del brand monitorato e dei competitor (**text mining** con espressioni regolari e alias);
4. calcola le metriche GEO e crea due grafici.

Nell'esempio il brand monitorato è **Segugio.it**, confrontato con gli altri comparatori (assicurazioni e luce/gas) e con le compagnie che vendono direttamente online. Le tre domande misurano tre cose diverse:
1. *"Dove posso trovare l'assicurazione più conveniente online?"*: visibilità di Segugio rispetto ai comparatori concorrenti;
2. *"Devo assicurare la mia Vespa, dammi l'assicurazione più conveniente."*: con una richiesta concreta, il chatbot cita un comparatore o manda subito l'utente a una compagnia?
3. *"Qual è il miglior sito per confrontare le offerte di luce e gas?"*: la visibilità di Segugio si estende oltre le assicurazioni, suo settore principale?

Domande e brand si cambiano in `config.py`.

## Metriche
| Metrica | Cosa misura |
|---|---|
| Tasso di menzione | % di risposte in cui il brand compare almeno una volta |
| AI Share of Voice | menzioni del brand / menzioni di tutti i brand monitorati |
| Ordine medio | in media, quanto presto il brand viene nominato (1 = per primo) |

Ogni risposta conta al massimo una volta per brand: una risposta che ripete un nome cinque volte non pesa più di una che lo cita una volta.

## Struttura del progetto
```
geo-tracker/
├── config.py        # modello, domande, brand e alias, ripetizioni, pausa
├── raccolta.py      # fase 1: invia le domande all'API e salva le risposte
├── analisi.py       # fase 2: trova i brand nel testo e calcola le metriche
├── grafici.py       # fase 3: grafici a barre
├── main.py          # avvia tutto il flusso
├── dati/            # risposte.csv (creato al primo avvio)
└── risultati/       # metriche.csv, tasso_per_domanda.csv, 3 grafici PNG
```

## Prerequisiti
- [Anaconda](https://www.anaconda.com/) installato
- una chiave API gratuita di Google Gemini ([aistudio.google.com](https://aistudio.google.com/), "Get API key")

## Installazione
Clona il repository ed entra nella cartella:
```bash
git clone https://github.com/filippopiccinelli1-glitch/geo-tracker.git
cd geo-tracker
```
Crea e attiva l'ambiente conda:
```bash
conda env create -f environment.yml
conda activate geo-tracker
```
Salva la chiave API come variabile dell'ambiente (resta solo sul tuo computer, non finisce su GitHub):
```bash
conda env config vars set GEMINI_API_KEY=la-tua-chiave
conda deactivate
conda activate geo-tracker
```

## Uso
Prima esecuzione (fa tutte le domande: con 3 domande x 10 ripetizioni e 5 secondi di pausa servono circa 3 minuti). Ogni risposta viene salvata subito: se il programma si interrompe, al prossimo avvio riparte da dove era arrivato.
```bash
python main.py
```
Le esecuzioni successive riusano le risposte salvate in `dati/risposte.csv` e chiedono a Gemini solo quelle che mancano (per esempio dopo aver cambiato una domanda in `config.py`), serve anche a evitare di non far vedere nulla se all'esame Gemini dovesse crashare. Per ricominciare da zero:
```bash
python main.py --nuova
```
Il programma stampa le tabelle nel terminale e salva tabelle e grafici nella cartella `risultati/`.

## Limiti
- Il modello usato (`gemini-3.1-flash-lite`, piano gratuito) è un modello leggero: le risposte possono differire da quelle dei modelli più potenti usati nell'app Gemini.
- Le risposte ottenute via API possono essere diverse da quelle che vede un utente nell'app del chatbot, dove entrano in gioco ricerca web, cronologia e personalizzazione.
- Il riconoscimento dei brand si basa su una lista di alias: un nome scritto in modo non previsto non viene contato, e alias troppo generici (es. "Facile") darebbero falsi positivi.
- I risultati valgono per il modello, la data e le domande scelte: con altri prompt la classifica può cambiare.

## Licenza
Distribuito con licenza MIT (vedi `LICENSE`). È stata scelta perché è la più semplice e permissiva: chiunque può riusare il codice, anche per altri progetti, purché citi l'autore.

## Autore
Filippo Piccinelli — IULM, LM-91 Intelligenza artificiale, impresa e società
