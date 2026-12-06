# ------------------------------------------------------------
# analisi.py — Fase 2: text mining sulle risposte
# Cerca i brand nel testo e calcola le metriche di visibilità GEO.
# ------------------------------------------------------------

import re            # espressioni regolari: per cercare parole dentro un testo
import pandas as pd

from config import BRAND, DOMANDE


def prima_posizione(testo, alias_brand):
    """Restituisce dove compare per la prima volta il brand nel testo
    (numero del carattere), oppure None se il brand non c'è."""
    posizioni = []
    for alias in alias_brand:
        # (?<!\w) e (?!\w) = l'alias deve essere una parola intera:
        # così "Segugio" non viene trovato dentro "Segugiolandia".
        # re.escape serve perché il punto di "Facile.it" ha un significato speciale nelle regex.
        schema = r"(?<!\w)" + re.escape(alias) + r"(?!\w)"
        trovato = re.search(schema, testo, flags=re.IGNORECASE)  # maiuscole/minuscole non contano
        if trovato:
            posizioni.append(trovato.start())
    return min(posizioni) if posizioni else None  # la prima volta in cui compare


def tabella_menzioni(risposte):
    """Per ogni risposta e ogni brand dice se il brand è citato
    e in che ordine (1 = il primo brand nominato nella risposta)."""
    righe = []
    for _, riga in risposte.iterrows():  # scorre le risposte una alla volta
        testo = str(riga["risposta"])
        # dizionario brand -> posizione nel testo (o None)
        posizioni = {brand: prima_posizione(testo, alias) for brand, alias in BRAND.items()}
        # lista dei brand citati, ordinati in base alla posizione (chi compare prima viene prima)
        citati = [brand for brand in BRAND if posizioni[brand] is not None]
        citati.sort(key=posizioni.get)
        for brand in BRAND:
            righe.append({
                "domanda": riga["domanda"],
                "ripetizione": riga["ripetizione"],
                "brand": brand,
                "citato": brand in citati,  # True / False
                "ordine": citati.index(brand) + 1 if brand in citati else None,
            })
    return pd.DataFrame(righe)


def calcola_metriche(menzioni):
    """Calcola le metriche per ogni brand:
    - tasso di menzione: in che % delle risposte compare il brand
    - share of voice: la sua quota sul totale delle menzioni di tutti i brand
    - ordine medio: in media, quanto presto viene nominato (1 = primo)
    Ogni risposta conta al massimo una volta per brand: una risposta che
    ripete il nome 5 volte non vale più di una che lo cita una volta."""
    metriche = menzioni.groupby("brand").agg(
        risposte_con_menzione=("citato", "sum"),  # True conta come 1, False come 0
        tasso_menzione=("citato", "mean"),        # media di True/False = quota di risposte con il brand
        ordine_medio=("ordine", "mean"),          # le risposte senza il brand vengono ignorate
    )
    metriche["tasso_menzione_%"] = metriche.pop("tasso_menzione") * 100
    metriche["share_of_voice_%"] = metriche["risposte_con_menzione"] / metriche["risposte_con_menzione"].sum() * 100
    return metriche.sort_values("share_of_voice_%", ascending=False).round(1)


def tasso_per_domanda(menzioni):
    """Tabella brand x domanda con il tasso di menzione (%),
    per vedere su quali domande un brand è forte o assente.
    Le domande diventano colonne D1, D2, D3... (più facili da leggere)."""
    tabella = menzioni.pivot_table(index="brand", columns="domanda", values="citato", aggfunc="mean")
    tabella = tabella[DOMANDE]  # colonne nello stesso ordine di config.py
    tabella.columns = [f"D{i}" for i in range(1, len(DOMANDE) + 1)]
    return (tabella * 100).round(0).sort_values("D1", ascending=False)
