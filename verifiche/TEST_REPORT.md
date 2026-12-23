# Report di verifica dello snapshot

Eseguito il 23 dicembre 2026.

- Sorgente sito: commit corrente corrispondente alla versione pubblicata 7.
- Riproducibilità: esecuzione del generatore in site/; SHA256 di tutti i file prima/dopo identici.
- Validazione: 23 pagine HTML, 15 progetti, 433 link locali verificati. Markup bilingue presente, pagine essenziali presenti, CTA in ogni progetto, nessun link locale rotto. Serie e distribuzione dei residenti riconciliano i totali.
- Smoke test: otto route locali HTTP 200; la route rimossa restituisce 404.
- DOCX: tre revisioni correnti (1) verificate e confrontate byte per byte con le copie locali; PDF rispettivamente 10, 19 e 11 pagine.
- Presentazione: 15 slide, confronto multiset dei testi del deck salvato con i testi dei layout di render; PDF riaperto e rasterizzato (1280×720) con differenza pixel pari a zero rispetto ai PNG in tutte le slide.
- Asset: hero.png identico byte per byte all'illustrazione generata originale.
- Verifica statica di possibili credenziali/URL firmati nei file testuali: nessuna corrispondenza. Non esportati repo Git, cookie, segreti o credenziali.
- Verifica di attualità delle fonti esterne, test di Nginx/Docker su server reale, pubblicazione su nuovo dominio e attivazione delle automazioni non effettuati; vanno concordati ed eseguiti nell'ambiente nuovo.
