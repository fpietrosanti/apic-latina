# APIC — archivio completo di migrazione
**Snapshot:** 23 dicembre 2026  
**Progetto:** Associazione Pontina Italo-Cinese (APIC) · 拉蒂纳省中意交流协会  
**Destinazione:** prosecuzione autonoma su server con Claude / Claude Code.

Questo archivio contiene la base di conoscenza e i sorgenti correnti del progetto, non semplicemente una copia delle pagine web. Può essere letto, ricostruito e sviluppato senza accesso a ChatGPT.

## Come iniziare

1. Estrarre lo ZIP in una directory di lavoro privata sul server.
2. Leggere **CLAUDE.md**, che specifica la missione, le decisioni vincolanti e i limiti di autonomia.
3. Leggere **conoscenza/BRIEF_E_DECISIONI.md** e i tre documenti in **documenti/markdown/**. I DOCX originali e i PDF corrispondenti sono in cartelle dedicate.
4. Per il sito, dalla directory APIC eseguire:

    python3 operazioni/validate.py
    python3 operazioni/serve.py --port 8000

   Aprire http://127.0.0.1:8000 (in caso di server remoto, tramite tunnel SSH). Questo serve il sito statico; nessun database, servizio o segreto è necessario.

5. Per modificare i contenuti, lavorare in site/, rigenerare e verificare:

    cd site
    python3 build-site.py
    cd ..
    python3 operazioni/validate.py

6. Per una messa online autonoma, vedere **operazioni/DEPLOY.md**, quindi scegliere hosting statico o Nginx su server. Il sito pubblico ChatGPT è un'istanza del prototipo, distinta da qualsiasi nuova installazione.
7. Per avviare il lavoro con gli agenti, leggere **operazioni/BACKLOG.md** e **operazioni/AUTOMAZIONI.md**. Le automazioni proposte non sono state ancora attivate.

## Mappa del pacchetto

| Cartella / file | Contenuto |
|---|---|
| CLAUDE.md | Handover da leggere per primo; istruzioni per la prosecuzione |
| site/ | Snapshot integrale dei sorgenti versionati, build Python, JSON bilingui, CSS, JS, HTML e asset; contiene il manifest originale di hosting, non segreti |
| site/dist/ | Sito pronto da pubblicare come contenuto statico: 23 pagine HTML (15 progetti) |
| documenti/docx/ | I tre Word correnti, versione Library 1, con bozza di statuto e atto costitutivo |
| documenti/pdf/ | PDF degli stessi tre documenti |
| documenti/markdown/ | Trascrizioni strutturate in formato AI-friendly, con tabelle e link |
| presentazione/ | Presentazione aggiornata di 15 slide: PDF, PNG, viewer HTML offline, testo e layout JSON |
| dati/ | CSV delle statistiche, delle ipotesi di crescita, indice progetti e fonti |
| conoscenza/ | Brief, decisioni, schede di progetto bilingui, quadro di stato e governance |
| operazioni/ | Backlog di avvio, deploy, procedure operative, strumenti di test e modello registro |
| verifiche/ | Provenienza, report di integrità, SHA256 dei contenuti |

## Stato effettivo

- Il sito è pubblico sul prototipo: https://apic-pontino-italia-cina.brainyshark8192.chatgpt.site/
- Versione pubblicata 7, commit sorgente d10f41deeb79beb61aac011444195749793d0d25. Snapshot allineato alla versione più recente verificata il 23/12/2026.
- Il progetto associativo è in fase costitutiva: nessun organo, patrocinio, partnership, evento o quota è presentato come già approvato. Le date e gli obiettivi rimangono ipotesi.
- Canali previsti: Gruppo Facebook, Gruppo WhatsApp, Gruppo WeChat. Non sono ancora stati forniti link d'invito o QR ufficiali.
- La ricerca territoriale e l'Osservatorio demografico e dei fabbisogni sono stati rimossi per decisione del promotore. **Cinesi a Latina** rimane solo informativa con dati 2020–2025.
- La presentazione è archiviata come PDF visivo (render delle slide), PNG e sorgente strutturato, non come esportazione PowerPoint nativa. La presentazione originale rimane in https://chatgpt.com/space/page_6f971a01a8f48191980c304641a7666b.

## Cosa non contiene

Non contiene token, credenziali, cookie, chiavi di API, directory Git private o dati personali di aderenti. I contatti e le fonti pubbliche conservati sono da verificare prima di qualsiasi comunicazione. Non sono incluse vecchie versioni superate del sito e dei documenti, né cronologie di chat estranee: le decisioni di progetto sono consolidate nel brief. Nessun servizio o automazione è stato attivato sul futuro server.

Validare il pacchetto prima di caricarlo in un repository o affidarlo a un agente. Installazioni, domini, canali e autenticazione richiederanno decisioni e credenziali del proprietario, da fornire separatamente tramite un gestore segreti.
