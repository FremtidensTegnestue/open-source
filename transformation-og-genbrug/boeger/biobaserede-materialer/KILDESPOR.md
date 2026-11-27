# Kildespor for Huset af mark, skov og hav

Originaludgaverne er hentet og de anvendte afsnit læst 27. november 2026. Kildehenvisninger står ved opslagene og i bogens bibliografi. [Kilderegistret](kilder.json) angiver URL, udgave, SHA-256, læsesteder og anvendelsesgrænse. Trykte sidetal og PDF-sider holdes adskilt. Originalfilerne er ikke genudgivet i repositoryet.

## Fra kilde til opslag

| Opslag | Grundlag | Hvad vi bruger det til |
| --- | --- | --- |
| 1 · Prøver | BUILD 2024:10, trykt s. 7; Andersen og Rasmussen, tabel 1 | Råvarer, færdige produkter og øvrige bestanddele skal skelnes. Ler er mineralsk. |
| 2 · Læsø | Realdania Byg 2013, trykt s. 27–28 / PDF 29–30 | Tre dokumenterede roller for ålegræs; uldnet udvendigt og hørstof ved loftet. Ingen rekonstruktion af huset eller genbrug af dets gamle klimatal. |
| 3 · Væggen | BUILD 2026:25, trykt s. 14–18 / PDF 16–20 | Funktioner og knudepunkter skal koordineres. Rapportens forslag til kommende konstruktionskatalog er ikke et allerede dokumenteret katalog. |
| 4 · Tykkelsen | Gutex Thermoflex, datablad 2026-08, PDF 1 og 4 | λD = 0,036 W/(m·K) og deklareret R ved 180 mm = 5,00 m²K/W. λB = 0,038 i databladets tyske beregningssammenhæng er en anden værdi. Intet dansk dimensioneringsvalg udledes. |
| 5 · Luften | BUILD 2026:25, trykt s. 25–27; BUILD 2024:10, trykt s. 41 | Diffusion og lufttransport er forskellige; tæthedsplanet og forbindelser skal hænge sammen. Der gives intet generelt sd-krav eller dampbremseprodukt. |
| 6 · Regnen | BUILD 2024:10, trykt s. 50–51 og 59–60 | Beskyttelse, afvanding og konstruktive overgange. Sokkel, fald og ventilationsåbninger er ikke dimensioneret her. |
| 7 · Forsøget | Andersen og Rasmussen 2025, metode, resultater og diskussion, PDF 4–10 | Tre belastninger og produktforskelle. Tørring i bokse uden låg ved ca. 23 °C / 45 % RF kan ikke overføres som tørretid til en lukket væg. |
| 8 · Lukningen | BUILD 2024:10, trykt s. 37–41 og 62–64 | Modtagelse, fugtbeskyttelse og kontrol før lukning. Ingen universel fugtgrænse. |
| 9 · Branden | Brandbank 2026, version 01, trykt s. 12–15, 28–29 og 70–73 / PDF-opslag 7–8, 15, 36–37 | Reaktion, beskyttelse og brandmodstand samt klassifikationens anvendelsesområde og gennemføringer. Væggen har ingen tildelt brandklasse. |
| 10 · Lyden | BUILD 2026:25, trykt s. 39–41 / PDF 41–43 | Lette konstruktioner, forbindelser og flankeveje. Ingen lydtal eller beregnet bygningsydelse. |
| 11 · Kulstoffet | EPD Danmark, guide 4, 2021, PDF 10–11, 14–17 og 31 | Referencegrundlag, livscyklusmoduler og biogent kulstof. Gamle overgangsfrister er historik. Ingen produkt- eller bygnings-LCA udføres. |
| 12 · Landskabet | Artelia 27.09.2024, PDF 8–10 og 39–41 | Scenarier, råvareoprindelse og allokering. Rapporten udelukker selv brug som produkt-EPD og kommercielt sammenligningsgrundlag. |
| 13 · Skruen | BUILD 2024:10, trykt s. 64–65; BUILD 2026:25, trykt s. 51–53 | Adgang, vedligehold og mulighed for adskillelse. Den viste skrueløsning er vores eget valgte princip; antal og bæreevne er ikke bestemt. |
| 14 · Mængden | Egen geometri; EPD Danmark, guide 4, PDF 11 | Fysisk mængde skal forbindes med kildens referenceenhed. Alle regnetrin findes i geometri.json. |

## Hvad forsøget faktisk viser

Andersen og Rasmussen tester nye, små produktprøver i tre gentagelser. Oversvømmelsen varer 24 timer; derefter afdrænes vandet, og prøverne tørrer i deres bokse uden låg. I forsøg 2 tilsættes vand svarende til 20 % af prøvens oprindelige vægt i boksens bund, og boksen lukkes. I forsøg 3 står prøven i en perforeret indre boks over vand og udsættes for meget fugtig luft; væske og prøve er adskilt. De to sidste er særskilte worst case-forsøg. Produkterne er ikke prøvet som bogens væg. Råvarens familienavn kan derfor ikke bruges som en generel rangordning af skimmelmodstand.

Artiklens tekst omtaler 14 materialer, mens tabel 1 har koderne 01–15, herunder mineralsk lerpuds. Vi gengiver produktafgrænsningen uden at gøre dette antal til et selvstændigt resultat eller gætte på den ekstra posts forsøgsrolle. Bogens tre små forsøgsdiagrammer viser belastningsprincipperne, ikke et målfast apparatur eller kopierede forsøgsdata.

## Tegningernes grundlag

De 14 tavler er tegnet særskilt til teksten. De bruger lige konturer, beskårne materialemønstre, mørkere snit og korte henvisninger. Blå pile viser transport eller et forløb. Røde pile viser bevægelse eller en særskilt vej; den røde streg uden pile i lufttæthedsdiagrammet er tæthedsplanet. Pilenes bredde er ikke en målt størrelse.

Den rumlige væg er samlet og grafisk åbnet, så syv funktioner bliver synlige. Snit A–A dannes af de samme 22 geometriske dele som rumfiguren. Proportionerne er læsemodellens, ikke en projekteret væg. Midterstolpen står mellem top- og bundstykke. Lægter uden for snitplanet ses stiplet. Lægter i to retninger viser underlag og et bagvedliggende facadehulrum. Diagrammet med det aftagelige bræt viser kun beklædning og fastgørelsesunderlag; ventilation og kontralægter er udeladt dér. Front, rumlig visning og vandret plansnit viser samme udtagning vinkelret på facaden samt genmontage. Brand, fugt, bevægelser og fastgørelser skal stadig afstemmes i et konkret projekt. Adskillelse er et tilvalg.

### Efterregning

Regneprøven har to ubrudte sidestykker på 1 m og to tværstykker imellem dem på 0,91 m. Tavlens fuger følger samme opdeling. Tværsnittet 45 × 180 mm er valgt til regneøvelsen, ikke dimensioneret.

- Trælængde: 2 × 1 + 2 × 0,91 = **3,82 m**.
- Trævolumen: 3,82 × 0,045 × 0,180 = **0,030942 m³**.
- Isolering: (1 − 2 × 0,045)² × 0,180 = **0,149058 m³**, vist som ≈ 0,149 m³.
- Kontrol: 0,030942 + 0,149058 = **0,180000 m³**, svarende til hele feltet.
- Et ubrudt fladelag er **1 m² før overlap**. Øvrige lag, samlinger, skruer, indkøb og spild er ikke mængdesat.
- Homogent isoleringslag: R = 0,180 / 0,036 = **5,00 m²K/W**, kontrolleret mod Gutex-tabellens deklarerede RD ved 180 mm. Det er ikke væggens U-værdi.

## Læse- og trykudgave

Begge udgaver sættes med seriens fælles skabelon: 170 × 240 mm beskåret, tekst og tavle over for hinanden, klikbare henvisninger og 36 sider inklusive omslag. Der følger også HTML til almindelig browserlæsning. SVG-tavlernes tekst er bevaret som tekst.

Digital kontrol omfatter hele satsen, afskæring, skrifter, links, de to regneprøver og særskilte gråtoneudsnit. Den erstatter ikke et fysisk prøvetryk eller en menneskelig læseprøve. Detaljerne er læremateriale og har ingen samlet projektspecifik eftervisning.

## Systematisk grafisk kontrol R03

Alle 14 tavler og omslaget er gennemgået enkeltvis. Konkrete rettelser omfatter fælles geometri for snit og rumfigur, entydige mål, materialeidentitet, overlæg og kildetro forsøgsprincipper. De primære arkitektoniske referencer bruges som grafisk grundlag. Se [grafiske referencer, læsesteder og anvendte greb](GRAFIK.md). De grafiske referencer ændrer ikke de otte fagkilders status eller tilføjer produkt- og klimadata. Regneprøverne er uændrede.
