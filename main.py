# ------------------------------------------------------------
# main.py — Punto di partenza del programma
# Uso:
#   python main.py          -> riusa le risposte salvate e chiede solo quelle mancanti
#   python main.py --nuova  -> rifà tutte le domande al chatbot da zero
# ------------------------------------------------------------

import os
import sys

from analisi import calcola_metriche, tabella_menzioni, tasso_per_domanda
from config import DOMANDE, MIO_BRAND
from grafici import grafico_barre, grafico_mio_brand_per_domanda, grafico_sentiment
from raccolta import raccogli_risposte
from sentiment import analizza_sentiment, frasi_con_brand, sentiment_per_brand

FILE_RISPOSTE = "dati/risposte.csv"
CARTELLA_RISULTATI = "risultati"


def main():
    # 1. RACCOLTA: riusiamo le risposte salvate e chiediamo solo quelle che mancano,
    #    così l'analisi si può rifare (e mostrare all'esame) senza chiamare l'API
    risposte = raccogli_risposte(FILE_RISPOSTE, nuova="--nuova" in sys.argv)

    # 2. ANALISI: troviamo i brand nelle risposte e calcoliamo le metriche
    menzioni = tabella_menzioni(risposte)
    metriche = calcola_metriche(menzioni)
    per_domanda = tasso_per_domanda(menzioni)

    print("\n=== Visibilità dei brand nelle risposte del chatbot ===")
    print(f"Risposte analizzate: {len(risposte)}\n")
    print(metriche.to_string())
    print("\n=== Tasso di menzione per domanda (%) ===")
    for i, domanda in enumerate(DOMANDE, start=1):  # legenda: D1, D2, D3...
        print(f"D{i} = {domanda}")
    print(per_domanda.to_string())

    # 2b. SENTIMENT: come ne parla il chatbot? (modello Transformer pre-addestrato)
    print("\nAnalizzo il sentiment delle frasi (la prima volta scarica il modello)...")
    frasi = analizza_sentiment(frasi_con_brand(risposte))
    sentiment = sentiment_per_brand(frasi)
    print("\n=== Sentiment delle frasi che citano ogni brand (%) ===")
    print(sentiment.to_string())

    # 3. RISULTATI: salviamo tabelle e grafici
    os.makedirs(CARTELLA_RISULTATI, exist_ok=True)
    metriche.to_csv(f"{CARTELLA_RISULTATI}/metriche.csv")
    per_domanda.to_csv(f"{CARTELLA_RISULTATI}/tasso_per_domanda.csv")
    grafico_barre(metriche, "share_of_voice_%", "AI Share of Voice",
                  f"{CARTELLA_RISULTATI}/share_of_voice.png")
    grafico_barre(metriche, "tasso_menzione_%", "% di risposte in cui il brand è citato",
                  f"{CARTELLA_RISULTATI}/tasso_menzione.png")
    grafico_mio_brand_per_domanda(per_domanda, f"{CARTELLA_RISULTATI}/{MIO_BRAND}_per_domanda.png")
    frasi.to_csv(f"{CARTELLA_RISULTATI}/frasi_sentiment.csv", index=False)  # per controllare frase per frase
    sentiment.to_csv(f"{CARTELLA_RISULTATI}/sentiment.csv")
    grafico_sentiment(sentiment, f"{CARTELLA_RISULTATI}/sentiment.png")

    sov = metriche.loc[MIO_BRAND, "share_of_voice_%"]
    print(f"\n{MIO_BRAND}: share of voice {sov}%. Risultati salvati in '{CARTELLA_RISULTATI}/'.")


# questa riga fa partire main() solo se lanciamo il file direttamente
if __name__ == "__main__":
    main()
