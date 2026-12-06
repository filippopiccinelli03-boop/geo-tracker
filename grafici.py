# ------------------------------------------------------------
# grafici.py — Fase 3: presentazione dei risultati
# Crea quattro grafici a barre e li salva come immagini PNG.
# ------------------------------------------------------------

import textwrap  # per andare a capo nelle etichette lunghe

import matplotlib
matplotlib.use("Agg")  # salva i grafici su file senza aprire finestre
import matplotlib.pyplot as plt

from config import DOMANDE, MIO_BRAND


def grafico_barre(metriche, colonna, titolo, percorso_png):
    """Grafico a barre orizzontali di una metrica; il nostro brand è evidenziato."""
    dati = metriche[colonna].sort_values()  # dal valore più basso al più alto
    # il nostro brand in blu, i competitor in grigio
    colori = ["#1f6feb" if brand == MIO_BRAND else "#b0b7c3" for brand in dati.index]

    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.barh(dati.index, dati.values, color=colori)
    for i, valore in enumerate(dati.values):  # scrive il numero accanto a ogni barra
        ax.text(valore + 0.5, i, f"{valore:.1f}%", va="center")
    ax.set_title(titolo)
    ax.set_xlabel("%")
    ax.set_xlim(0, max(dati.max() * 1.15, 1))  # un po' di spazio per le etichette
    ax.spines[["top", "right"]].set_visible(False)  # toglie i bordi inutili
    fig.tight_layout()
    fig.savefig(percorso_png, dpi=150)
    plt.close(fig)


def grafico_mio_brand_per_domanda(per_domanda, percorso_png):
    """Grafico a barre verticali: in che % delle risposte compare il nostro brand,
    domanda per domanda. Mostra su quali temi è visibile e su quali no."""
    valori = per_domanda.loc[MIO_BRAND]  # la riga del nostro brand (D1, D2, D3...)
    # sotto ogni barra, la domanda intera spezzata su più righe
    etichette = [f"{col}\n{textwrap.fill(d, 28)}" for col, d in zip(valori.index, DOMANDE)]

    fig, ax = plt.subplots(figsize=(8, 5))
    ax.bar(etichette, valori.values, color="#1f6feb")
    ax.tick_params(axis="x", labelsize=8)  # carattere più piccolo per le domande
    for i, valore in enumerate(valori.values):  # scrive il numero sopra ogni barra
        ax.text(i, valore + 2, f"{valore:.0f}%", ha="center")
    ax.set_title(f"% di risposte che citano {MIO_BRAND}, per domanda")
    ax.set_ylim(0, 110)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(percorso_png, dpi=150)
    plt.close(fig)


def grafico_sentiment(sentiment, percorso_png):
    """Barre orizzontali "impilate": per ogni brand, la quota di frasi
    positive (verde), neutre (grigio) e negative (rosso)."""
    dati = sentiment.sort_values("positivo_%")  # il brand più positivo in alto
    fig, ax = plt.subplots(figsize=(8, 5))
    sinistra = [0] * len(dati)  # dove inizia ogni pezzo di barra
    for colonna, colore, nome in [("positivo_%", "#2da44e", "positivo"),
                                  ("neutro_%", "#b0b7c3", "neutro"),
                                  ("negativo_%", "#cf222e", "negativo")]:
        ax.barh(dati.index, dati[colonna], left=sinistra, color=colore, label=nome)
        sinistra = [a + b for a, b in zip(sinistra, dati[colonna])]  # il pezzo dopo parte da qui
    ax.set_title("Sentiment delle frasi che citano ogni brand")
    ax.set_xlabel("% delle frasi")
    ax.set_xlim(0, 100)
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.15), ncol=3)  # legenda sotto il grafico
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(percorso_png, dpi=150)
    plt.close(fig)
