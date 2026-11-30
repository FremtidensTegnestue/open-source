# Kildespor for Huset af mark, skov og hav

## Dokumentationsstatus · R19

Essayet har et fagligt relevant og sporbart kildegrundlag med henvisninger ved alle 14 opslag. Kildetype og anvendelsesgrænse skal læses sammen: forskning, historisk case, producentdata og scenarier dokumenterer forskellige ting. Egne principvalg og regnegeometri fremgår særskilt. Der er ikke gennemført en fuld uafhængig udsagn-for-udsagn-kontrol af hele bogen eller en samlet kontrol mod aktuelle standardkrav. Loftrettelsen i R07 viser, at en relevant kilde ikke sikrer korrekt dækning, når det afgørende afsnit overses. To supplerende lydkilder er læst på nettet uden verificeret originalhash; det er en sporbarhedsgrænse, ikke i sig selv en kvalitetsdom. Principtegningerne er ikke projektspecifikt efterviste konstruktioner.

De otte oprindelige PDF-udgaver blev hentet og de anvendte afsnit læst 27. november 2026. Relevante afsnit er genlæst ved diagramkontrollen til R05; to supplerende begrebskilder er læst via webadgang, uden verificeret originalhash. Kildehenvisninger står ved opslagene og i bogens bibliografi. [Kilderegistret](kilder.json) angiver URL, udgave, SHA-256, læsesteder og anvendelsesgrænse. Trykte sidetal og PDF-sider holdes adskilt. Originalfilerne er ikke genudgivet i repositoryet.

## Fra kilde til opslag

| Opslag | Grundlag | Hvad vi bruger det til |
| --- | --- | --- |
| 1 · Prøver | BUILD2024:10, trykt7; Andersen/Rasmussen, tabel1; Søuld Acoustic Mats og Acoustic Boards FR, aktuelle1sidesdatablade | Råvarer, udvalgte dele, byggeformer og øvrige bestanddele skelnes. Hampefibre og skæver har hver sin vej; ålegræs vises som måtte med bindefibre og FR-plade med bindefibre og brandhæmmer. Ler er mineralsk. |
| 2 · Læsø | Realdania Byg 2013, trykt s. 26-29 og 43-45 / PDF 28-31 og 45-47 | Tre roller; uldnet udvendigt samt træramme, fyld, tværlister, stout og hørstof i loftspanelet. Hæftning og omtalt klikmontage. Ingen rekonstruktion af huset eller genbrug af dets gamle klimatal. |
| 3 · Væggen | BUILD 2026:25, trykt s. 14–18 / PDF 16–20 | Funktioner og knudepunkter skal koordineres. Rapportens forslag til kommende konstruktionskatalog er ikke et allerede dokumenteret katalog. |
| 4 · Tykkelsen | Gutex Thermoflex, datablad 2026-08, PDF 1, 3 og 4 | λD = 0,036 W/(m·K). Deklareret R<sub>D</sub> er 3,30 ved 120 mm og 5,00 m²·K/W ved 180 mm. λB = 0,038 i databladets tyske beregningssammenhæng er en anden værdi. Intet dansk dimensioneringsvalg udledes. |
| 5 · Luften | BUILD 2024:10, trykt s. 41, BUILD 2026:25, trykt s. 26, Lstiburek RR-0412 og pro clima KAFLEX, PDF 1–3 | To uafhængige transportveje. Én kabelmanchet vises forfra og i længdesnit. A viser den elastiske kontakt om kablet og B klæbeflangen på membranen. |
| 6 · Regnen | BUILD 2024:10, trykt s. 51 og 59–60, NPI bilag 1B s. 10, Building America ved figur 6 | Regnskærmens to vandveje, overlæg og åbent bundindtag. FNR og DBI er grafiske referencer for blød isolering. |
| 7 · Forsøget | Andersen og Rasmussen 2025, metode, resultater og diskussion, PDF 4–10 | Tre belastninger og produktforskelle. Tørring i bokse uden låg ved ca. 23 °C / 45 % RF kan ikke overføres som tørretid til en lukket væg. |
| 8 · Lukningen | BUILD 2024:10, trykt s. 37–41 og 62–64 | Modtagelse, fugtbeskyttelse og kontrol før lukning. Ingen universel fugtgrænse. |
| 9 · Branden | Brandbank 2026, version 01, trykt s. 12–15, 28–29 og 70–73 / PDF-opslag 7–8, 15, 36–37 | Reaktion, beskyttelse og brandmodstand samt klassifikationens anvendelsesområde og gennemføringer. Væggen har ingen tildelt brandklasse. |
| 10 · Lyden | BUILD2026:25 PDF41–43; GyprocHåndbog9 kap4.4, trykt454/456; NRC soundPATHS, begrebsafsnit | Lette konstruktioner og kontrol, absorption/refleksion samt direkte og flankerende lydveje. Ingen lydtal, fuld energibalance eller beregnet bygningsydelse. |
| 11 · Kulstoffet | EPD Danmark, guide 4, 2021, PDF 10–11, 14–17, 31 og 33 | Referencegrundlag, livscyklusmoduler og biogent kulstof. Gamle overgangsfrister er historik. Ingen produkt- eller bygnings-LCA udføres. |
| 12 · Landskabet | Artelia 27.09.2024, PDF 8–10 og 39–41 | Scenarier, råvareoprindelse og allokering. Rapporten udelukker selv brug som produkt-EPD og kommercielt sammenligningsgrundlag. |
| 13 · Skruen | BUILD 2024:10, trykt s. 64–65; BUILD 2026:25, trykt s. 51–53 | Adgang, vedligehold og mulighed for adskillelse. Den viste skrueløsning er vores eget valgte princip; antal og bæreevne er ikke bestemt. |
| 14 · Mængden | Egen geometri; EPD Danmark, guide 4, PDF 11 | Fysisk mængde skal forbindes med kildens referenceenhed. Alle regnetrin findes i geometri.json. |

## Hvad forsøget faktisk viser

Andersen og Rasmussen tester nye, små produktprøver i tre gentagelser. Oversvømmelsen varer 24 timer; derefter afdrænes vandet, og prøverne tørrer i deres bokse uden låg. I forsøg 2 tilsættes vand svarende til 20 % af prøvens oprindelige vægt i boksens bund, og boksen lukkes. I forsøg 3 står prøven i en perforeret indre boks over vand og udsættes for meget fugtig luft; væske og prøve er adskilt. De to sidste er særskilte worst case-forsøg. Produkterne er ikke prøvet som bogens væg. Råvarens familienavn kan derfor ikke bruges som en generel rangordning af skimmelmodstand.

Artiklens tekst og tabel 1 omfatter 14 materialer, herunder mineralsk lerpuds. Materialekoderne går fra 01 til 15, men kode 11 indgår ikke i tabellen. Den tidligere note om en ekstra tabelpost var forkert og er rettet ved optælling af de faktiske rækker. Bogens tre små forsøgsdiagrammer viser belastningsprincipperne, ikke et målfast apparatur eller kopierede forsøgsdata.

## Tegningernes grundlag

De 14 tavler er tegnet særskilt til teksten. De bruger lige konturer, beskårne materialemønstre, mørkere snit og korte henvisninger. Blå pile viser transport eller et forløb. Røde pile viser bevægelse eller en særskilt vej; på tavle 05 er membranen lerfarvet, gummiet mørkt og flangen lys. Stiplede pile viser diffusion og en fuldt optrukket pil viser luftens vej i en åben spalte. Pilenes bredde er ikke en målt størrelse.

Den rumlige væg er samlet og grafisk åbnet, så syv funktioner bliver synlige. Snit A–A dannes af de samme 22 geometriske dele som rumfiguren. Proportionerne er læsemodellens, ikke en projekteret væg. Midterstolpen står mellem top- og bundstykke. Lægter uden for snitplanet ses stiplet. Lægter i to retninger viser underlag og et bagvedliggende facadehulrum. Diagrammet med det aftagelige bræt viser kun beklædning og fastgørelsesunderlag; ventilation og kontralægter er udeladt dér. Front, rumlig visning og vandret plansnit viser samme udtagning vinkelret på facaden samt genmontage. Skruerne skal være fri af lægterne før udtagning, og brættet skal fastgøres igen efter tilbageføring. Brand, fugt, bevægelser og fastgørelser skal stadig afstemmes i et konkret projekt. Adskillelse er et tilvalg.

### Efterregning

Regneprøven har to ubrudte sidestykker på 1 m og to tværstykker imellem dem på 0,91 m. Tavlens fuger følger samme opdeling. Tværsnittet 45 × 180 mm er valgt til regneøvelsen, ikke dimensioneret.

- Trælængde: 2 × 1 + 2 × 0,91 = **3,82 m**.
- Trævolumen: 3,82 × 0,045 × 0,180 = **0,030942 m³**.
- Isolering: (1 − 2 × 0,045)² × 0,180 = **0,149058 m³**, vist som ≈ 0,149 m³.
- Kontrol: 0,030942 + 0,149058 = **0,180000 m³**, svarende til hele feltet.
- Et ubrudt fladelag er **1 m² før overlap**. Overlap kan øge den indbyggede mængde; tilskæring og spild kan øge den bestilte. Øvrige lag, samlinger, skruer, indkøb og spild er ikke mængdesat. Omregning til kildens masseenhed kræver dokumenteret densitet eller produktvægt.
- Homogent isoleringslag: R<sub>D</sub> = 0,180 / 0,036 = **5,00 m²K/W**, kontrolleret mod Gutex-tabellens deklarerede R<sub>D</sub> ved 180 mm. Databladets særskilte R-række har 4,70 ved samme tykkelse; betegnelserne må ikke ombyttes. Det er ikke væggens U-værdi.

## Læse- og trykudgave

Begge udgaver sættes med seriens fælles skabelon: 170 × 240 mm beskåret, tekst og tavle over for hinanden, klikbare henvisninger og 36 sider inklusive omslag. Der følger også HTML til almindelig browserlæsning. SVG-tavlernes tekst er bevaret som tekst.

Digital kontrol omfatter hele satsen, afskæring, skrifter, links, de to regneprøver og særskilte gråtoneudsnit. Den erstatter ikke et fysisk prøvetryk eller en menneskelig læseprøve. Detaljerne er læremateriale og har ingen samlet projektspecifik eftervisning.

## Systematisk grafisk kontrol R03

Alle 14 tavler og omslaget er gennemgået enkeltvis. Konkrete rettelser omfatter fælles geometri for snit og rumfigur, entydige mål, materialeidentitet, overlæg og kildetro forsøgsprincipper. De primære arkitektoniske referencer bruges som grafisk grundlag. Se [grafiske referencer, læsesteder og anvendte greb](GRAFIK.md). De grafiske referencer ændrer ikke de otte fagkilders status eller tilføjer produkt- og klimadata. Regneprøverne er uændrede.

## Suppleret kildegrundlag ved diagramkontrol123

Lydtavlens rumakustiske forklaring var ikke dækket af den hidtidige lydisolationsrapport alene. [Gyprocs begrebsafsnit](https://www.saint-gobain.dk/sites/mac3.saint-gobainv2.dk/files/2021-05/Gyproc%20H%C3%A5ndbog-Kapitel%204.4%20Rumakustik.pdf#page=6) og [NRCs definitioner](https://nrc.canada.ca/en/research-development/products-services/software-applications/soundpaths-web-application-predict-sound-transmission-between-rooms) er derfor læst særskilt. Vi bruger principperne, ikke producentens produktværdier eller de ældre nationale regel-/programbeskrivelser. Originalernes bytehash er ikke verificeret for disse to webadgange; det står som manglende i kilderegistret. De otte tidligere original-PDFer og deres kildehash er bevaret.

## Forklaringskontrol R05 · 30. november 2026

Alle 14 tavler er læst i rækkefølge mod et konkret forståelsesformål. 13 er rettet; landskabstavlen er bevaret. Nye rettelser omfatter blandt andet råvareforgrening, fyldets synlige volumen, præcise henvisninger, R<sub>D</sub>-betegnelse, reelle åbninger for luft, vand og prøveboksens perforering, leverancens luftafstand, brandbeskyttet materiale, lydabsorption, mulige kulstofforløb, frigørelse/genfastgørelse samt regnefigurens flugtende isolering. Billedtekster og brødtekst er afstemt med det faktisk tegnede.

De fysiske regnetal er bevaret. Den tidligere note om 15 tabelposter i fugtartiklen er rettet efter optælling af de 14 faktiske rækker; et spring i ID-rækken er ikke en ekstra observation. De otte oprindelige kildehash bevares. De to nye begrebskilders manglende originalhash står eksplicit i registret. Ingen konstruktionsgodkendelse, målt ydeevne eller fuld LCA følger af disse principtegninger.


## Tegningsrevision R06 · 30. november 2026

R06 retter visuel forståelse efter13 konkrete R03-kommentarer og spørgsmålet om signatur for halm, hamp og ålegræs. Det grafiske referencegrundlag og adgangsgrænser står i [GRAFIK.md](GRAFIK.md); originale hash og læsesteder står i [grafiske-referencer.json](grafiske-referencer.json). De ti eksisterende fagkildeposter, herunder de otte originale PDF-hash, er uændrede. Nye referencer er grafisk praksis, ikke supplerende produktdata eller tekniske godkendelser.

Råvareform vises særskilt fra snitsignatur. Isoleringens sløjfesignatur følges af navn og vareform. De 22 vægdele og den fysiske mængdeprøve er uændrede. Vægfigurens overflader har nu korrekt geometrisk skjulning; snit A–A udledes fortsat af modellen. Mængdetavlen er ændret til forside og snit B–B uden ændring af 3,82 m træ, 1 m² fladelag eller 0,149058 m³ isolering. Oplagsafdækningens stativ og polstringens sammenhængende hørstofhud er tegnede principper, ikke rekonstrueret historisk udførelse.

Den første foreløbige beskrivelse af FNR som krydsskravering blev rettet ved faktisk visuel læsning: det er krydsende isoleringssløjfer med runde vendinger. En cachetekst og et gammelt link er ikke bevis for den aktuelle fils indhold eller tilgængelighed. Den fungerende officielle URL er fastholdt sammen med PDF 40/trykt 38. Ingen manglende originalhash er gættet, og ingen normfuldtekst er erklæret læst.


## Loftets lag R07 · 30. november 2026

Brugerens nye markering på R03 side7 gav en ny gennemgang af selve loftspanelet. R06 havde gjort figuren roligere, men viste stadig en udokumenteret træplade, en frit hængende fyldlinse og kun ét stoflag. Den tidligere kontrol havde brugt bogens overordnede beskrivelse, mens den detaljerede polstringsbeskrivelse stod senere.

Den samme original fra2013 er nu genlæst på PDF30-31 og45-47 (trykt28-29 og43-45). Trykt44 angiver først inderstoffet stout, der beskrives som brandhæmmende, og dernæst det synlige stof. Trykt45 beskriver tværlister nedfældet i flugt med trærammen og endelig hæftning efter midlertidig opspænding. Trykt43 omtaler klikmontage. Værkstedsfotos på trykt28 og44-45 viser stramt betræk om panelkanterne. De krumme specialelementer ved kip/ovenlys på trykt28 bruges ikke som form for det viste almindelige panel.

Tavle02 viser derfor et fladt, lodret principudsnit i monteret orientering, med rummet under panelet: træramme, ålegræs og en lokalt gennemskåret tværliste, så stout og yderst synligt hørstof. Begge tekstiler føres om kanten til principiel hæftning i træet. Lagene er tegnet i kontakt; tekstiltykkelserne er grafisk forstørret. Snittet opfinder ingen massiv bagplade, limning, tagopbygning, fastgørerdimensioner eller klikbeslag. Det giver ikke en brandklassifikation.

Kilderegistrets læsesteder og anvendelsesgrænse er opdateret; originalens bytehash er uændret. Øvrige ni fagposter, øvrige tavler og fysisk mængdegrundlag er bevaret. Nyt fagligt fund har ændret figur og brødtekst ved kilden; en generel note om principtegning kunne ikke erstatte den nødvendige rettelse.


## Historik: forkastet grafisk fortsættelse R08 · 30. november 2026

Brugerens markering på R03-omslaget er omsat til en meget fin stiplet kontur i læsemodellens frontplan. Den viser den grafisk fjernede frontbeklædnings tænkte fortsættelse. Tre frie kanter forbindes til den bevarede del; ingen nye fysiske dele, mængder eller mål tilføjes. Stiplingen er en læsehjælp og dokumenterer ikke en faktisk skjult konstruktion. De øvrige 14 SVG'er og alle fagkildeposter er uændrede i denne revision.


## Omslagets klink og lagfølge R09 · 30. november 2026

R08's stiplede fortsættelse er forkastet af Thais og fjernet. Omslaget læses nu udefra, med almindelige rektangulære ru brædder, uden fer, not eller fals. Dybden prioriteres med stregvægt. Bræddernes hældning skaber overlæg; der er ikke blot tilføjet vandrette fugestreger. Afstandslisterne er lodrette, og bagved ligger et frit hulrum foran vindspærren. Startunderlaget ligger udvendigt foran listerne. Resten af væggen er åbnet trinvist for at bevare alle syv funktioners synlighed.

[Center for Bygningsbevaring: *Træbeklædninger i Danmark*, Søren Vadstrup, januar 2010](https://www.bygningsbevaring.dk/uploads/files/anvisninger/9-ANVISN_Traefacader.pdf#page=4) er læst på PDF/trykt side 4 og 6. Side 4 skelner den almindelige klink fra falsede profiler; side 6 omtaler ventileret bagside. Originalfilens hash og afgrænsningen står i [det grafiske register](grafiske-referencer.json). Historisk byggeskik er ikke en aktuel dokumentation af hele væggens ydeevne. Originalen og dens tegninger genudgives ikke.

19 × 150 mm og lodret stigning 125 mm er vores egne illustrative parametre. De fastlægger geometrien i denne figur; de er ikke dimensioneringskrav eller et specifikt leverandørprodukt. Syv funktioner betyder her: 1) regnskærm, 2) afstandslister/facadehulrum, 3) vindspærre, 4) træskelet med isolering, 5) tæthedsplan, 6) installationsrum, 7) indvendig beklædning. En forside uden etiketter erstatter ikke en teknisk lagbeskrivelse.

Dette omslag er en selvstændig udvendig variant. Tavle 3's 22 dele og 18 snitdele samt `geometri.json` er bevaret. Der ændres ingen projektmængder, materialevalg eller klima-/pristal. Fastgørelsesmønster og detaljer ved top, bund, hjørner, åbninger samt brandtiltag er ikke projekteret. De ti fagkildeposter og de otte oprindelige PDF-hash er bevaret; der er tilføjet én afgrænset omslagsreference i det grafiske register.


## Omslagets læsbarhed R10 · 30. november 2026

Kun omslagets formidling er viderebearbejdet: skrå parallelvisning, én samlet åbning over to hele klinkbrædder, bredere isoleringsfag, synlige hulrum, lettere bræddekanter og fine materialestreger. Almindelige rektangulære ru brædder uden fer, not eller fals bevares med samme bredde, tykkelse, lodrette stigning og faktiske overlæg. Ingen ny produkt-, klima-, styrke-, fugt- eller branddata er tilføjet. Kilderegistre og deres hash er uændrede fra R09.

De grafisk åbnede lag er ikke virkelige ubeskyttede afslutninger eller et vindueshul. Den vandrette blotlagte flade er et grafisk snit gennem isoleringsfyldet; den er ikke en projekteret sålbænk. Afskæringer, proportioner og markeringer tjener læsningen. En korrekt illustrativ kontakt er ikke en eftervisning af fastgørelse eller udførelse.


## Fuld lagvisning R11 · 30. november 2026

Omslaget er ændret til en delvist eksploderet læsemodel. Fire grupper af samme væg er trukket grafisk fra hinanden. Det er ikke fire vægge og ikke en angivelse af fysiske afstande mellem lag. Egentlige luft-/installationshulrum vises ved lægter foran deres bagflader. De syv funktioner har nu hver en aflæselig flade eller et frit felt.

Fire ru rektangulære brædder har samme illustrative 19 × 150 mm og lodrette stigning 125 mm som tidligere. Der er hverken fer, not eller fals. Installationszonen er illustreret som 45 mm, alene som formidlingsvalg i denne tegning; den er ikke projekteret til pavillonen. De øvrige proportioner og komponentmål er ligeledes læsegeometri. De grafiske translationsafstande indgår ikke i geometri.json eller nogen fysisk mængde. Ingen nye materiale-, klima-, pris-, styrke- eller systemdata er tilføjet.


## Større omslagsmotiv R12 · 30. november 2026

Omslagets billedfelt er udvidet fra 92 til 110 mm efter Thais' præcisering om modulet. Alle 15 SVG'er, kildeposter og regnegeometri er uændrede. Forstørrelsen er grafisk sats; den angiver ingen nye fysiske mål eller egenskaber.


## Genkendelige råvarer R13 · 30. november 2026

Kun tavle 1 på side 5 er gennemtegnet. BUILD 2024:10, PDF 8/trykt 7, er genlæst for råvareeksempler og mulige tilsætninger. Andersen og Rasmussen, PDF 3–4, figur 1 og tabel 1, skelner prøve 06 (blød plade af hampefibre) fra prøve 09 (hård blok med hampeskæver og kalkmørtel). Tabelrækkens vareform bruges; figurtekstens generelle ord “hardboards” anvendes ikke som betegnelse for blokken. Tegningen er ikke et produktmatch eller en fuldstændig materialesammensætning. Den påstår ingen bærende funktion eller ydeevne.

Realdania Byg 2013, PDF 29/trykt 27, beskriver ålegræsfyld i netstrømper af uld. Tavlen navngiver derfor både fyld og net og mærker eksemplet “Læsø · Det Moderne Tanghus”. Den præcisering skelner projektets uldnet fra den ældre tradition med snoede og bundne vaskere. Det er ikke en almen produktstandard for ålegræs. Den eksisterende fagpost og originalhash bevares; en direkte henvisning er tilføjet på opslagets tekstside.

Tre afgrænsede formstudier supplerer tegningen: FNR, PDF 31/trykt 29, for halmballens stråretning og bindinger; Texas A&M AgriLife, PDF 1, tekst og figurtekst, for hampestænglens bastfibre og træagtige kerne; Hanlon og Voss, feltguide fra juli 1975, PDF 15–16/trykt 14–15, for Zostera marinas båndformede blade og stumpe spidser. Feltguidens originale udgave er kontrolleret; et nyere datoindeks er ikke dens udgivelsesår. NOAA er arkivvært, ikke forfatter. Tørre bladvendinger er egne formidlingsvalg; hele plantens morfologi vises ikke.

AgriLife kunne læses som PDF-tekst og figurtekst via webadgang, men lokal originalhentning gav HTTP 403. Vi har derfor ingen verificeret originalhash og erklærer ikke fotoet visuelt kontrolleret. Denne adgangsgrænse fremgår af det grafiske register. Ingen nye tekniske, landbrugs-, klima- eller høstrettighedspåstande følger af formstudierne. Alle illustrationer er egne vektorer; kildebilleder og original-PDFer genudgives ikke.


## Visuel bearbejdning og flere ålegræsformer R14 · 30. november 2026

Side5 er viderebearbejdet efter Thais' visuelle kritik og henvisning til Søuld. Prøverne har forskellige kanter, proportioner og konturstyrke. Træ, halm og ålegræs vises som par uden stor procespil; hampens bastfibre og skæver har særskilte ledere til de respektive stængeldele og hver sin fine produktpil.

Ålegræs vises nu som to aktuelle Søuld-former: Acoustic Mats og Acoustic Boards FR. Begge officielle1sidesdatablade er hentet og visuelt læst30.11.2026, via producentens produktsider. Mats:40mm, ålegræs og bi-komponentbindefibre, uden FR-tilsætning i den navngivne variant. Boards FR:18mm, ålegræs, bi-komponentbindefibre og brandhæmmer. Side5s egne formtegninger bruger tykkelsesforholdet40:18. Øvrige proportioner og materialestreger er illustrative; de viser ikke en fælles målestok, præcis fibersammensætning eller fremstillingsopskrift. Uldnettet på side7 er fortsat Læsø-projektets historiske eksempel.

Der tilføjes to fagposter med verificeret originalhash, læsested og anvendelsesgrænse. De ti tidligere fagposter, otte oprindelige PDF-hash og alle otte grafiske poster fraR13 bevares. Producentens lyd-, brand-, klima-, certificerings- og cirkularitetstal er ikke importeret eller overført til læsemodellen. Produktfotos er kun privat formreference; billeder og PDFer genudgives ikke. Geometri/regnetal og pavillonens materialevalg er uændrede.


## Tanghuset som opført i 2013 · R15

Det åbne kassettefag er tegnet efter arbejdsbeskrivelsen og fotografiet på trykt s. 26–27. På fotografiet af det monterede facadeudsnit på trykt s. 34 ses lange vandrette bundter mellem lodrette trækanter. Trykt s. 27 beskriver facadens lærkerammer og de større bundter på granrafter på taget. De fire vandrette rækker i tavlens udsnit viser kun en del af en ramme. [Kassetter og uldnet](https://rbbk.imgix.net/media/1815/bogen-om-det-moderne-tanghus-paa-laesoe.pdf?fm=pdf#page=28) · [Facadefotografi](https://rbbk.imgix.net/media/1815/bogen-om-det-moderne-tanghus-paa-laesoe.pdf?fm=pdf#page=36)

Snittet gennem det flade loftspanel læses fra rummet indad gennem lyst hørstof og inderstof af stout til polstringsfyldet. Den nedfældede tværliste holder ålegræsset og flugter med rammen. Hæftningen er vist principielt. Tegningen udelader de midlertidige blåsøm og forstørrer de to tekstiler grafisk. Den dokumenterer hverken en fastgørelsesafstand eller en ydeevne. [Møbelpolstrerens arbejdsbeskrivelse, trykt s. 44–45](https://rbbk.imgix.net/media/1815/bogen-om-det-moderne-tanghus-paa-laesoe.pdf?fm=pdf#page=46)

Tavlen viser huset ved opførelsen. Bygherren oplyser, at den nye ejer fjernede den synlige tang på tag og gavl i 2016. Det er grundlaget for oplysningen på side 6. [Realdania By & Bygs projektside](https://realdania.dk/projekter/tanghuse-paa-laesoe-det-moderne-tanghus)

## Vægopbygningen på side 9 · R16

Væggen er tegnestuens læsemodel. BUILD-referencen i kapitel 3 vedrører samspillet mellem funktioner og knudepunkter. Placering, lagnumre og snit er afledt af vores egen model. R16 ændrer læseretning, projektion og henvisninger. Modellens 22 dele har samme koordinater som i R15. Snitplanet gennemskærer 18 af dem. Top- og bundstykket og to vandrette facadelægter ligger uden for planet. De indvendige lag er delvist fjernet i læsemodellen for at vise opbygningen. De afkortede flader er tegnegreb og angiver ingen fysisk åbning i en færdig væg.

## Isoleringen på side 11 · R17

Tavlen bruger R = d / λ for stationær, endimensional varmeledning vinkelret gennem et homogent lag. Tykkelsen sættes ind i meter. Enhedskontrollen giver m / [W/(m·K)] = m²·K/W. Ved samme temperaturforskel mellem lagets flader bliver varmefluxen mindre, når R bliver større.

| Eksempel | d i m | λ i W/(m·K) | Beregnet R i m²·K/W | Producentens R<sub>D</sub> i m²·K/W |
| --- | ---: | ---: | ---: | ---: |
| Gutex Thermoflex | 0,180 | 0,036 | 5,00 | 5,00 |
| Samme træfibermåtte | 0,120 | 0,036 | ≈ 3,33 | 3,30 |
| Tænkt materiale | 0,180 | 0,045 | 4,00 | Ingen produktdeklaration |

De første to rækker bruger samme deklarerede λ<sub>D</sub> fra databladets side 1. I tredje række er λ en valgt undervisningsværdi. Kolonnen med beregnet R bruger kvotienten før afrunding. Producentens R<sub>D</sub> aflæses for den konkrete tykkelse og holdes særskilt fra databladets R-række på det tyske beregningsgrundlag. I en projekteret væg skal den relevante designværdi for materialet, de parallelle veje gennem træ og isolering, øvrige lag og overflademodstande fastlægges. [Producentens tabel for 120 mm](https://www.gutex.de/Downloads/PDF/Technisches%20Datenblatt/gutex-thermoflex_technisches-datenblatt_de-de.pdf#page=3) · [Tabellen for 180 mm](https://www.gutex.de/Downloads/PDF/Technisches%20Datenblatt/gutex-thermoflex_technisches-datenblatt_de-de.pdf#page=4)

## Lufttæthed og kabelmanchet · R18

BUILD 2024:10, afsnit 5.3.2, og [Lstibureks afsnit om fugttransport](https://buildingscience.com/documents/reports/rr-0412-insulations-sheathings-and-vapor-retarders/view) ligger bag de to eksempler. Pilenes retning afhænger af den viste forskel i henholdsvis vanddamptryk og lufttryk. Tegningen giver hverken fugtmængder, dampmodstand eller et luftskiftetal.

Den tidligere ring omkring kablet gjorde det vanskeligt at afgøre, hvor tætningen sad. Et foto og montagetrinnene på side 1 i [producentens montagevejledning](https://proclima-pdm.moll-group.eu/documents/KAMODU/application_guide/KAFLEX.pdf?language=en-xx#page=1) viser gummiets forstansede hul og den flade selvklæbende manchet. Producentens krav til underlag og montage står på side 2–3. I snittet er tykkelserne forstørret for at vise begge kontakter. Modhold under montage er en arbejdshandling. Der er ikke indført en permanent bagplade i væggen. Kontrol af den faktiske udførelse og måling af bygningens lufttæthed kræver en konkret byggesag.

## Omslagets frie brætender · R18

Princippet for vandrette rå brædder på klink følger Center for Bygningsbevarings anvisning om træfacader, PDF-side 4. Den nye sammenhængende prøve har fire brædder og en fri ende ud over modulets sidekant. Fremspring, synligt endetræ og lag, der er skåret tilbage af hensyn til læseren, er vores egne tegnevalg. Figurerne på side 9 og mængdegrundlaget følger fortsat deres egne læsemodeller.

## Facadefoden på side 15 · R19

BUILD 2024:10, trykt s. 51 og 59–60, beskriver beskyttelse mod regn og den lagdelte ydervæg. NPI viser en ventileret regnskærm over en skrå inddækning med en fri vandnæse foran soklen. Fugtspærren under træbundremmen har sin egen placering. Building America beskriver, hvordan det vandafledende lag overlapper inddækningens opkant, og hvordan insektbeskyttelse ved lægternes underender tillader luftpassage. Bogens to udsnit er egne principtegninger. I en konkret konstruktion vælger man en kompatibel tilslutning for plade eller dug og dokumenterer frit åbningsareal, fald, overlæg, frihøjde, insektbeskyttelse og brandtiltag. [NPI, bilag 1B, detalje 1](https://www.npi.dk/nordisk-pladeimport/wp-content/uploads/2025/06/montagevejl_egger-DHF.pdf#page=10) · [Building America, træbeklædt regnskærm, trin 1–4](https://basc.pnnl.gov/resource-guides/flashing-bottom-exterior-walls)

For isoleringssignaturen er FNR's lodrette vægsnit og DBI's tegnede vægfag genlæst. De viser afrundede løkker på tværs af faget med gentagelse i dets længderetning. I bogens snit ligger blød isolering på bundremmen og inden for vindspærren. Signaturen angiver materialets form i snit. Råvare, produkt, densitet og brandegenskaber kan først tilskrives en konkret vare, når denne er valgt. [FNR, trykt s. 38](https://www.fnr.de/fileadmin/Mediathek/526/526-Leitfaden-Strohbau-2024.pdf#page=40) · [DBI, snit s. 6](https://brandogsikring.dk/files/Pdf/FogU/Wuh/Covering%20used%20in%20the%20project%20WoodUpHigh.pdf#page=6)
