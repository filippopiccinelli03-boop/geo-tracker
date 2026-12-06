# ------------------------------------------------------------
# sentiment.py — Fase 2b: sentiment analysis
# Per ogni brand prende le frasi in cui il chatbot lo nomina
# e le classifica come positive, neutre o negative con un
# modello Transformer pre-addestrato (libreria Hugging Face).
# ------------------------------------------------------------

import re            # espressioni regolari: per pulire e dividere il testo
import pandas as pd
from transformers import pipeline  # la stessa libreria dell'esempio del prof

from analisi import prima_posizione  # funzione già usata per trovare i brand
from config import BRAND, MODELLO_SENTIMENT


def dividi_in_frasi(testo):
    """Pulisce il testo dal formato Markdown e lo divide in frasi."""
    testo = re.sub(r"\(https?://[^)]*\)", "", testo)  # toglie i link tra parentesi
    testo = re.sub(r"[*#\[\]]", "", testo)            # toglie asterischi, cancelletti e quadre
    # una nuova frase inizia dopo . ! ? seguiti da uno spazio, oppure a ogni "a capo"
    frasi = re.split(r"(?<=[.!?])\s+|\n+", testo)
    return [frase.strip() for frase in frasi if len(frase.strip()) > 3]  # scarta i pezzetti vuoti


def frasi_con_brand(risposte):
    """Crea una tabella con una riga per ogni frase che nomina un brand.
    Se una frase nomina due brand, compare due volte (una per brand)."""
    righe = []
    for testo in risposte["risposta"]:
        for frase in dividi_in_frasi(str(testo)):
            for brand, alias in BRAND.items():
                if prima_posizione(frase, alias) is not None:  # il brand è nella frase
                    righe.append({"brand": brand, "frase": frase})
    return pd.DataFrame(righe)


def analizza_sentiment(frasi):
    """Aggiunge a ogni frase il sentiment previsto dal modello e la sua sicurezza."""
    # pipeline = "catena" già pronta: tokenizzazione -> modello -> etichetta
    classificatore = pipeline("sentiment-analysis", model=MODELLO_SENTIMENT)
    # truncation=True taglia le frasi troppo lunghe per il modello
    risultati = classificatore(list(frasi["frase"]), truncation=True, batch_size=16)
    frasi["sentiment"] = [r["label"].lower() for r in risultati]  # positive / neutral / negative
    frasi["sicurezza"] = [round(r["score"], 2) for r in risultati]  # probabilità da 0 a 1
    return frasi


def sentiment_per_brand(frasi, minimo_frasi=5):
    """Per ogni brand: quante frasi lo nominano e che % è positiva, neutra, negativa.
    Teniamo solo i brand con almeno `minimo_frasi` frasi: con meno, la % non è affidabile."""
    # tabella a doppia entrata brand x sentiment, in % su ogni riga (ogni brand somma a 100)
    tabella = pd.crosstab(frasi["brand"], frasi["sentiment"], normalize="index") * 100
    # colonne sempre nello stesso ordine; se una classe non compare mai, vale 0
    tabella = tabella.reindex(columns=["positive", "neutral", "negative"], fill_value=0)
    tabella.columns = ["positivo_%", "neutro_%", "negativo_%"]  # nomi in italiano
    tabella.insert(0, "frasi", frasi["brand"].value_counts())  # numero di frasi per brand
    tabella = tabella[tabella["frasi"] >= minimo_frasi]
    return tabella.sort_values("positivo_%", ascending=False).round(1)
