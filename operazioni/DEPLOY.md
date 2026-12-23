# Sviluppo, anteprima locale e deploy autonomo

## Architettura esistente (nessuna dipendenza runtime)

Sito statico HTML/CSS/JavaScript. Il generatore Python usa solo la libreria standard; JSON bilingui e dataset si trovano in site/. Il generatore eseguito dalla cartella site scrive in site/dist. Non usa API, database o autenticazione. Il selettore lingua usa localStorage del browser, non raccoglie dati su server. Dist contiene anche gli asset sorgente editorial.css, editorial.js, hero.png. Non svuotare dist senza ripristinare questi asset. In caso di rimozione di schede cancellare anche HTML obsoleti, quindi validare.

## Anteprima

Dalla radice APIC:

    python3 operazioni/validate.py
    python3 operazioni/serve.py --port 8000

Server di sviluppo in ascolto solo su 127.0.0.1. Per un server remoto, sulla propria macchina utilizzare un tunnel SSH autorizzato verso la porta remota 8000, e poi visitare http://127.0.0.1:8000. Non esporre pubblicamente il server Python.

## Hosting statico

Caricare solo il contenuto di site/dist come document root del virtual host desiderato. Non pubblicare directory documenti, conoscenza, operazioni o credenziali. Il sito non richiede il servizio ChatGPT. Conservare sito originale fino a conferma della migrazione.

Esempio Nginx (file operazioni/nginx.conf): abilita anche URL senza estensione e 404 per schede eliminate. Configurare TLS, dominio e reverse proxy secondo l'infrastruttura scelta. Nel caso Docker, dalla radice APIC:

    docker build -f operazioni/Dockerfile -t apic-site:local .
    docker run --rm -p 127.0.0.1:8080:80 --name apic-preview apic-site:local

Aprire http://127.0.0.1:8080. Questo è un esempio per staging locale, non una pubblicazione. Il Dockerfile usa un'immagine Nginx da registry: verificare versione e pin a digest prima del deployment reale. Il deploy preferito può anche essere semplice rsync/sFTP su un server già configurato; effettuare prima backup e validazione.

## Repository, CI e rollback

1. Creare un repository privato; importare lo ZIP estratto. Non importare token, file .env, cookie o account. Conservare sito origine e release corrente come baseline, mantenere la separazione fra contenuto pubblico e repo privato. Il manifest .openai/hosting.json è storico del prototipo e non serve per Nginx.
2. Ogni branch modifica JSON e generatore, poi esegue build e test. Se si aggiornano documenti, aggiornare i dati e i documenti coinvolti con trasparenza.
3. Pubblicare prima in staging con URL protetto; revisione umana IT/ZH, mobile, link e contenuti. Richiedere autorizzazione prima di associare dominio o pubblicare in produzione.
4. Conservare release numerate, copia del dist precedente e checksum. Deploy atomico con cambio symlink o immagine, non aggiornamenti in place. In caso di errori ripristinare release precedente. Test di smoke: home, progetti, pagina dati, CTA, almeno un progetto, lingua e 404.
5. Automatizzare le sole verifiche non distruttive; nessun segreto in codice.

## Migrazione dei dati e dei canali
Non esistono adesioni gestite dal sistema, dati personali o database da trasferire. I link dei gruppi Facebook, WhatsApp e WeChat devono essere veri inviti amministrati dal gruppo promotore. Lo stesso vale per account social e QR. Dopo la conferma, aggiornare sorgente e pagina, verificare pubblico IT/ZH e policy. Non trasformare il portale in un sistema di raccolta dati senza una finalità definita, approvazione, minimizzazione, sicurezza e informativa.

## Nota sulla versione ChatGPT
Il codice è stato ottenuto dal commit pubblico attualmente pubblicato nel prototipo (versione 7). La nuova istanza potrà servirlo integralmente in modo indipendente. Non sono incluse credenziali di pubblicazione, né esiste in questo ZIP un collegamento attivo per modificare l'istanza ChatGPT: mantenerla o ritirarla è una decisione del proprietario.
