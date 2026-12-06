# ------------------------------------------------------------
# raccolta.py — Fase 1: raccolta dei dati
# Fa ogni domanda al chatbot (Google Gemini) più volte
# e salva tutte le risposte in un CSV.
# ------------------------------------------------------------

import os          # per leggere la chiave API e creare cartelle
import time        # per fare una pausa tra una domanda e l'altra

import pandas as pd  # per creare la tabella delle risposte e salvarla in CSV
import requests      # per inviare le domande all'API di Gemini via internet

from config import DOMANDE, MODELLO, PAUSA_SECONDI, RIPETIZIONI, TEMPERATURA

# Indirizzo dell'API di Gemini: il nome del modello fa parte dell'indirizzo
URL_API = f"https://generativelanguage.googleapis.com/v1beta/models/{MODELLO}:generateContent"


def chiedi_al_chatbot(domanda):
    """Invia una domanda a Gemini e restituisce il testo della risposta."""
    chiave = os.environ.get("GEMINI_API_KEY")  # la chiave non è scritta nel codice
    if not chiave:
        raise SystemExit("Manca la chiave: imposta la variabile GEMINI_API_KEY (vedi README).")

    for tentativo in range(5):  # al massimo 5 tentativi
        risposta = requests.post(
            URL_API,
            # la chiave API dimostra a Google chi siamo
            headers={"x-goog-api-key": chiave},
            # il messaggio: SOLO il testo della domanda, nel formato richiesto da Gemini
            json={
                "contents": [{"parts": [{"text": domanda}]}],
                "generationConfig": {"temperature": TEMPERATURA},
            },
            timeout=60,  # se dopo 60 secondi non risponde, ci fermiamo
        )
        # 429 = troppe richieste, 500/503 = server di Google sovraccarico:
        # sono problemi temporanei, quindi aspettiamo 30 secondi e riproviamo
        if risposta.status_code in (429, 500, 503):
            print(f"  Gemini occupato (errore {risposta.status_code}), aspetto 30 secondi e riprovo...")
            time.sleep(30)
            continue
        if not risposta.ok:  # qualsiasi altro errore: mostriamo il messaggio di Google e ci fermiamo
            raise SystemExit(f"Errore da Gemini: {risposta.text}")
        dati = risposta.json()  # trasforma la risposta in un dizionario Python
        # la risposta può essere divisa in più pezzi ("parts"): li uniamo
        pezzi = dati["candidates"][0]["content"]["parts"]
        return "".join(pezzo.get("text", "") for pezzo in pezzi)
    raise SystemExit("Gemini continua a rifiutare le richieste: riprova più tardi.")


def raccogli_risposte(percorso_csv, nuova=False):
    """Fa ogni domanda RIPETIZIONI volte e salva le risposte in un CSV.
    Se il CSV esiste già, riusa le risposte salvate e chiede a Gemini solo
    quelle che mancano. Con nuova=True ricomincia da zero."""
    # 1. partiamo dalle risposte già salvate (se ci sono)
    righe = []
    if os.path.exists(percorso_csv) and not nuova:
        righe = pd.read_csv(percorso_csv).to_dict("records")  # lista di dizionari, uno per risposta
        righe = [r for r in righe if r["domanda"] in DOMANDE]  # solo domande ancora in config.py
    gia_fatte = {(r["domanda"], r["ripetizione"]) for r in righe}  # coppie già raccolte

    # 2. chiediamo a Gemini solo le coppie (domanda, ripetizione) che mancano
    os.makedirs(os.path.dirname(percorso_csv), exist_ok=True)  # crea la cartella "dati" se non c'è
    for domanda in DOMANDE:
        for ripetizione in range(1, RIPETIZIONI + 1):
            if (domanda, ripetizione) in gia_fatte:
                continue  # questa l'abbiamo già: passiamo alla prossima
            print(f"Domanda: {domanda[:50]}... | ripetizione {ripetizione}/{RIPETIZIONI}")
            testo = chiedi_al_chatbot(domanda)
            righe.append({"domanda": domanda, "ripetizione": ripetizione, "risposta": testo})
            # salviamo subito: se il programma si interrompe, non perdiamo niente
            pd.DataFrame(righe).to_csv(percorso_csv, index=False)
            time.sleep(PAUSA_SECONDI)  # pausa per non superare i limiti del piano gratuito

    print(f"Risposte disponibili: {len(righe)} (salvate in {percorso_csv})")
    return pd.DataFrame(righe)
