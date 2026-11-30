# Huset af mark, skov og hav

Biobaserede materialer fra råvare til bygningsdel. Følg fibre fra bordets materialeprøver ind i væggen, ud mod vejret og frem til den næste reparation. Det Moderne Tanghus på Læsø giver et historisk nedslag; en egen læsemodel forbinder bogens spørgsmål om varme, fugt, brand, lyd, ressourcer og mængder.

[Læs bogen som PDF](bog.pdf?raw=true) · [Læs i browseren](bog.html) · [Trykfil med udfald](tryk.pdf?raw=true) · [Kilder og tegningsgrundlag](KILDESPOR.md) · [Grafiske referencer og greb](GRAFIK.md)

36 sider, 14 illustrerede opslag. Samme bogformat og sats som seriens øvrige fortællende bind. Revideret læseudgave R19, 30. november 2026. Illustrationerne er principtegninger; bogen indeholder ingen frigivne udførelsesdetaljer.

På side 15 i R19 kan man følge vandet til drypkanten og luften ind under brættet. Snitsignaturen for blød isolering går fra kant til kant i det isolerede felt og stopper ved bundremmen.

R18 viser forsiden med rå brædder på klink og et synligt fremspring ved modulets kant. På side 13 kan man følge vanddampen gennem membranen, luften langs kablet og de to kontakter i en kabelmanchet.

R17 viser på side 11, hvordan enten en tyndere måtte eller en højere varmeledningsevne ændrer lagets varmemodstand. Regnestykket kan efterprøves i Gutex’ datablad.

R16 giver væggen på side 9 én gennemgående nummerering fra inde til ude. Snit A–A viser præcis de dele, det vandrette plan skærer. Laglisten står direkte ved snittet.

R15 viser tre anvendelser af ålegræs i Det Moderne Tanghus ved opførelsen i 2013. På side 7 kan man følge de vandrette facadebundter mellem trækanterne og de to stoflag rundt om loftspanelets kant.

R14 omkomponerer side 5 som fire par af materialeprøver. Store procespile er fjernet fra de entydige par. Kanter, overflader og stregvægt skelner den faste plade, den bløde måtte, presset halm og blokken med skæver; ålegræs vises nu som både akustikmåtte og akustikplade FR fra Søuld. Læsø-projektets uldnet bliver på side7. Kun hampens nødvendige forgrening beholder to fine pile. Prøverne har illustrative proportioner og er ikke tegnet i samme målestok.

R13 gennemtegner råvareopslaget på side 5: stamme, hule kornstrå, hampens lange fibre og skæver samt tørre ålegræsblade. Hver byggeform får sin egen struktur og en præcis beskrivelse under tegningen. Uldnettet er knyttet til Læsø-kilden. Omslag og øvrige tavler er bevaret.

R12 giver omslagsfiguren mere plads: 110 mm mod tidligere 92 mm. Figurens lag og geometri er uændrede. R11 ændrede omslaget til fire grafisk adskilte grupper, så hele vægopbygningen bliver synlig. R10 skjulte fortsat vindspærre, hulrum og indvendig beklædning for meget. Klinkbrædder, facadelægter med vindspærre, isoleret træskelet samt tæthedsplan, installationsrum og indvendig plade har nu tydelige flader. Gruppernes afstand er en grafisk forklaring. Almindelige ru rektangulære brædder uden fer, not eller fals bevares. Tavle 3 og regnegeometrien er uændrede. Se [grafisk grundlag](GRAFIK.md) og [kildespor](KILDESPOR.md).

## I bogen

1. [Fire prøver på bordet](bog.html#proever)
2. [Det viltre græs på Læsø](bog.html#laesoe)
3. [Væggen er et samarbejde](bog.html#vaeggen)
4. [Hvad gør de 180 millimeter?](bog.html#tykkelsen)
5. [Den åbning, øjet overser](bog.html#luften)
6. [Regnen møder først en kant](bog.html#regnen)
7. [Låget tages af](bog.html#forsoeget)
8. [Dagen før væggen lukkes](bog.html#lukningen)
9. [Tre spørgsmål til branden](bog.html#branden)
10. [Lyden finder en anden vej](bog.html#lyden)
11. [Et minus er en begyndelse](bog.html#kulstoffet)
12. [Materialet har en adresse](bog.html#landskabet)
13. [Den skrue, nogen skal finde](bog.html#skruen)
14. [Tilbage ved én kvadratmeter](bog.html#maengden)

## Brug og arbejd videre

Manuskriptet kan åbnes direkte i en browser uden installation. En AI kan læse [HTML-teksten](bog.html), [de præcise regneprøver](geometri.json) og [kilderegistret](kilder.json). Bed den skelne mellem kildens oplysning, bogens eget princip og det, dit projekt stadig skal eftervise.

Alle [tavler er redigerbare SVG-filer](figurer/), genereret af [tegn.py](tegn.py). De er egne tegninger, ikke aftegninger af kildernes illustrationer. Der følger ingen SolidCraft-model med dette bind: transportveje, forsøgsopstillinger og regnskabsfaser er forklarende diagrammer.

For at gendanne tavlerne og sætte PDF-filerne bruges seriens eksisterende værktøjer:

```sh
python3 transformation-og-genbrug/boeger/biobaserede-materialer/tegn.py
CHROMIUM=/sti/til/chromium node bogserie/byg.cjs biobaserede-materialer
```

Se [seriens bygning og trykformat](../../../bogserie/README.md). Trykfilen er i læserækkefølge med 3 mm udfald, ikke et pålagt trykark. Et fysisk prøvetryk på det valgte papir skal vurderes før oplag. Tekst og egne tegninger følger repositoryets licens; originalkildernes vilkår bevares.

[Alle fortællende bind](../README.md) · [Hele bogserien](../../../bogserie/README.md)
