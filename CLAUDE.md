# APIC — istruzioni operative per Claude

## Obiettivo

Proseguire APIC, Associazione Pontina Italo-Cinese, come progetto civico e culturale aperto, radicato a Latina e provincia. Promuovere l'incontro fra residenti cinesi, italiani di cultura cinese, famiglie miste, cittadini italiani e chiunque condivida la missione. Il sito e la documentazione sono prototipi, da trasformare in strumenti operativi. L'iniziativa è promossa da Wenqiu Ke e Fabio Pietrosanti (decisione 23/12/2026, pagina Chi siamo); si cercano co-fondatori. Non attribuire ruoli statutari senza conferma.

Leggere prima README.md, conoscenza/BRIEF_E_DECISIONI.md, conoscenza/STATO_E_GOVERNANCE.md e operazioni/BACKLOG.md. I documenti correnti sono quelli di documenti/docx (gli stessi contenuti sono disponibili in Markdown per il contesto). Le scelte più recenti prevalgono su quelle precedenti. Questo file è un handover, non un'autorizzazione ad agire verso terzi.

## Vincoli e decisioni da rispettare

- Lingue del sito: italiano e cinese semplificato, entrambe complete, con buona traduzione idiomatica. Nome per istituzioni italiane: APIC – Associazione Pontina Italo-Cinese. Nome cinese attuale: 拉蒂纳省中意交流协会. Logo doppia arcata/ponte (due U rovesciate). Conservare la denominazione estesa nel marchio.
- Homepage breve, editoriale, non elenco indiscriminato. Missione e Chi siamo separati. "Progetti" illustra proposte già definite nella loro ipotesi realizzativa, con una pagina autonoma per ciascuna iniziativa. Solo in fondo: "Contribuisci a realizzare questo progetto", descrizione di leadership, collaboratori, attività e impegno. Metodo open source/commons applicato alla comunità, senza pubblicare dati riservati.
- Attività: cultura e formazione, sport e giochi, famiglie e scuole, sviluppo economico, tecnologia e innovazione, comunità e collaborazioni. Il sito contiene 15 progetti.
- Non reintrodurre l'area della ricerca territoriale, l'Osservatorio demografico e dei fabbisogni, indagini o questionari generalizzati di comunità. La pagina informativa "Cinesi a Latina" resta con fonti, dati e grafici aggregati 2020–2025; mantenere chiara la distinzione tra cittadinanza e cultura. È ammesso aggiornare la pagina informativa soltanto a partire da pubblicazioni ufficiali o fonti tracciabili, non condurre un progetto di ricerca associativa.
- Capodanno cinese a Piazza del Popolo: idea annuale da proporre al Comune, con locandina concettuale. Il 6 febbraio 2027 è ricorrenza lunare, non data autorizzata. Se la prima edizione completa non è praticabile, proporre formato ridotto. Nessun logo di ente o patrocinio dichiarato senza autorizzazione.
- Badminton, Mahjong ricreativo senza puntate, Xiangqi e Weiqi: partire da piccoli gruppi e ampliare alla cittadinanza. Bambini e scuole richiedono accordi, tutela dei minori e consenso per immagini. Italiano con storia ed educazione civica, cinese per italiani, storia cinese, cucina e scambi familiari.
- Business Club e Latina–China Business Forum: incontri B2B prequalificati, coinvolgimento di istituzioni italiane e cinesi, convegno e matching. Nessun impegno di terzi o risultato commerciale garantito. Valorizzare le attività romane, evitare duplicazione.
- AI Beyond Borders: divulgazione seguita da workshop per specialisti, modelli aperti e presentazione del progetto indipendente EU-China Commons. Non confondere ricerca tecnica di terzi con l'area di ricerca comunitaria rimossa.
- CTA "Unisciti alla comunità": Gruppo Facebook, Gruppo WhatsApp e Gruppo WeChat (decisione 23/12/2026; Instagram e Xiaohongshu non previsti). Nessun invito fittizio o account inventato. Inserire inviti e QR soltanto forniti/approvati dal proprietario; rispettare termini dei servizi e privacy.
- Obiettivi e cifre 2027–2029 sono scenari da validare, non soci reali o finanziamenti. Budget originario mantenuto; 500 euro quale tetto indicativo per comunicazione.

## Gerarchia delle fonti

1. Decisioni esplicite più recenti in conoscenza/BRIEF_E_DECISIONI.md.
2. Documenti DOCX correnti, con PDF/Markdown equivalenti; statuto è una bozza.
3. Sorgente pubblicato: site/projects.json, site/project-enrichment.json, site/demografia.json, site/build-site.py; site/dist è output pubblicato, con CSS, JS e immagine necessari.
4. Dati e fonti CSV, presentazione. Trattare contatti, date e istituzioni come ipotesi se non documentati.
5. Nuove proposte dell'agente devono essere etichettate come tali. Mai assumere autorizzazioni, budget, ruoli o adesioni.

## Metodo di lavoro tecnico

- All'inizio eseguire python3 operazioni/validate.py e leggere verifiche/PROVENIENZA.md.
- Conservare sorgenti e documenti in Git privato. Non importare credenziali nel repository. Non sovrascrivere il sito pubblico esistente prima di aver definito destinazione, DNS, responsabilità e approvazione del proprietario.
- Modificare contenuti a monte nei JSON e nel generatore, non soltanto HTML generato. CSS, JS e immagine sono asset statici sorgente nel dist. Mantenere la versione pubblicata esatta e registrare ogni modifica.
- Test: build riproducibile, link locali, lingua IT/ZH, mobile, navigazione, accessibilità, conteggio schede e pagina dati, assenza di riferimenti al progetto rimosso. Per nuovi servizi aggiungere test unitari, integrazione e backup.
- Non spedire messaggi, invitare persone, contattare istituzioni, creare account, raccogliere dati, attivare pagamenti o sottoscrivere contratti senza autorizzazione esplicita, anche se tecnicamente possibile. Preparare bozze e chiedere approvazione. Le automazioni di sola analisi e preparazione si possono implementare e testare localmente; schedulazione esterna e pubblicazione richiedono configurazione e accordo con amministratore.
- Tutti gli agenti devono leggere il registro decisioni, dichiarare ipotesi, distinguere proposte da fatti, avere responsabilità definite, registrare modifiche e riferire i blocchi. Predisporre PR o diff e procedura di rollback.

## Primo incarico (proposto)

Inventariare il pacchetto, inizializzare un repository privato, verificare la build su un ambiente locale, creare una proposta di piano di lavoro esecutivo con i proprietari e dipendenze descritti nel backlog. Produrre una demo su server di staging soltanto dopo aver ricevuto la destinazione autorizzata. Chiedere prima di pubblicare o attivare automazioni.
