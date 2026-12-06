# ------------------------------------------------------------
# config.py — Impostazioni del progetto
# È l'unico file da modificare per cambiare settore, domande o brand.
# ------------------------------------------------------------

# Modello di Google Gemini a cui facciamo le domande (gratuito con il free tier).
# Se Google lo ritira, basta sostituire il nome con uno disponibile in AI Studio.
MODELLO = "gemini-3.1-flash-lite"

# Secondi di pausa tra una domanda e l'altra.
# Il piano gratuito di Gemini accetta poche richieste al minuto:
# con 5 secondi ne facciamo circa 12 al minuto.
PAUSA_SECONDI = 5

# Quante volte ripetiamo la stessa domanda.
# Un LLM non risponde sempre uguale: ripetendo la domanda
# otteniamo una percentuale invece di un singolo risultato "a caso".
RIPETIZIONI = 10

# Temperatura: quanto il modello è "creativo" (0 = sempre uguale, 1 = molto vario).
# 0.7 è un valore tipico, simile all'uso normale di un chatbot.
TEMPERATURA = 0.7

# Le domande che un utente potrebbe fare a un chatbot (i "prompt").
# Ognuna misura una cosa diversa:
DOMANDE = [
    # 1. visibilità generale di Segugio rispetto ai comparatori concorrenti
    "Dove posso trovare l'assicurazione più conveniente online?",
    # 2. richiesta concreta: il chatbot cita un comparatore o manda subito a una compagnia?
    "Devo assicurare la mia Vespa, dammi l'assicurazione più conveniente.",
    # 3. la visibilità di Segugio si estende oltre le assicurazioni (luce e gas)?
    "Qual è il miglior sito per confrontare le offerte di luce e gas?",
]

# Modello pre-addestrato per la sentiment analysis (Hugging Face).
# XLM-RoBERTa multilingue, addestrato su tweet etichettati in 8 lingue (italiano compreso).
# Classi: positive, neutral, negative. Si scarica da solo al primo avvio (circa 2 GB, una volta sola).
MODELLO_SENTIMENT = "cardiffnlp/twitter-xlm-roberta-base-sentiment"

# Il brand di cui vogliamo misurare la visibilità
MIO_BRAND = "Segugio.it"

# Tutti i brand da contare, ognuno con i modi in cui può essere scritto (alias).
# Attenzione agli alias ambigui: "Facile" o "Prima" da soli non vanno bene,
# perché sono anche parole comuni ("è facile...", "prima di tutto...").
BRAND = {
    # comparatori (i concorrenti diretti di Segugio)
    "Segugio.it": ["Segugio.it", "Segugio"],
    "Facile.it": ["Facile.it"],
    "6sicuro": ["6sicuro", "6sicuro.it"],
    "Assicurazione.it": ["Assicurazione.it"],
    "ComparaSemplice": ["ComparaSemplice", "ComparaSemplice.it"],
    # compagnie assicurative (vendono direttamente, senza comparatore)
    "Prima": ["Prima.it", "Prima Assicurazioni"],
    "Allianz Direct": ["Allianz Direct"],
    "Genertel": ["Genertel"],
    "Verti": ["Verti"],
    "Quixa": ["Quixa"],
    "Linear": ["Linear"],
    "ConTe.it": ["ConTe.it"],
    "Zurich Connect": ["Zurich Connect"],
    "UnipolSai": ["UnipolSai", "Unipol"],
    # comparatori di luce e gas (concorrenti di Segugio sulla domanda 3)
    "SOStariffe": ["SOStariffe", "SOStariffe.it"],
    "Selectra": ["Selectra"],
    "Switcho": ["Switcho"],
    "Luce-gas.it": ["Luce-gas.it"],
    "Portale Offerte ARERA": ["Portale Offerte", "ilportaleofferte"],
}
