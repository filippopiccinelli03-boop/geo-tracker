# Acknowledgments

## Fonti e ispirazione
- Il progetto si ispira ai tool open source di monitoraggio della visibilità nei motori generativi (GEO), in particolare **PromptBeacon** e **Foundamental**, che misurano quanto spesso un brand viene citato dagli LLM rispetto ai competitor. Il codice di questo repository è stato scritto da zero, in forma ridotta e didattica.
- Le definizioni di *tasso di menzione* e *AI share of voice* seguono le metriche comunemente usate nel settore GEO/AEO.
- Il concetto di Generative Engine Optimization viene dal paper *GEO: Generative Engine Optimization* (Aggarwal et al., KDD 2024).
- Le risposte analizzate sono generate dall'API di **Google Gemini** (modello `gemini-3.1-flash-lite`, piano gratuito).
- La sentiment analysis usa il modello pre-addestrato **cardiffnlp/twitter-xlm-roberta-base-sentiment** (Barbieri, Espinosa Anke, Camacho-Collados, *XLM-T: Multilingual Language Models in Twitter for Sentiment Analysis and Beyond*, LREC 2022) tramite la libreria **Hugging Face Transformers**, come nell'esempio di sentiment analysis del corso.
- Struttura della documentazione (README, LICENSE, ACKNOWLEDGMENTS) secondo le indicazioni del corso di Data Mining and Text Analytics (Prof. Alessandro Bruno, IULM, A.A. 2026-2027).

## Uso dell'AI generativa
Io (umano) ho scelto il tema, le domande e i brand da monitorare, configurato l'ambiente conda, eseguito e verificato il codice e scritto la documentazione finale. La struttura del codice e la prima versione dei file sono state sviluppate in vibe coding con l'assistenza di **Claude** (Anthropic); ogni riga è stata poi rivista e commentata per poterla spiegare.
