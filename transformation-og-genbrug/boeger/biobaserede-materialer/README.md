# Huset af mark, skov og hav

Biobaserede materialer fra råvare til bygningsdel. Følg fibre fra bordets materialeprøver ind i væggen, ud mod vejret og frem til den næste reparation. Det Moderne Tanghus på Læsø giver et historisk nedslag; en egen læsemodel forbinder bogens spørgsmål om varme, fugt, brand, lyd, ressourcer og mængder.

[Læs bogen som PDF](bog.pdf?raw=true) · [Læs i browseren](bog.html) · [Trykfil med udfald](tryk.pdf?raw=true) · [Kilder og tegningsgrundlag](KILDESPOR.md) · [Grafiske referencer og greb](GRAFIK.md)

36 sider, 14 illustrerede opslag. Samme bogformat og sats som seriens øvrige fortællende bind. Revideret læseudgave R10, 30. november 2026. Illustrationerne er principtegninger; bogen indeholder ingen frigivne udførelsesdetaljer.

R10 omarbejder omslaget fra smalle lodrette striber til ét samlet vægstykke med en bred åbning og en skrå parallelvisning. To gennemgående brædder samler motivet, og enklere endekonturer skiller klinkoverlæggene. R09s princip bevares: almindelige ru brædder på klink uden fer, not eller fals. Trinvise åbninger bevarer alle syv funktionelle lag. Omslaget er en selvstændig variant; tavle 3 og dens fælles snitmodel er uændrede. Kildestatus fra R08 er bevaret. R07 rettede desuden loftspanelets lag efter den detaljerede håndværksbeskrivelse: træramme og nedfældede tværlister, ålegræsfyld, inderstof stout og synligt hørstof. Den udokumenterede hængende fyldlinse er fjernet. R06 behandlede de foregående 13 tegningskommentarer til R03. Råvarerne er genkendelige studier med tekst under, konstruktionernes snit bruger velkendte signaturer, lagfiguren har geometrisk afgjort synlighed, og mængderne vises i ortogonal forside og snit. Oplagring, loft, brand, kulstofforløb og landskab er omtegnet; omslaget har roligere flader, og bagsiden er typografisk. Se [grafisk grundlag](GRAFIK.md) og [kildespor](KILDESPOR.md). Regnetal og fagkilder er bevaret. Digital egenkontrol er ikke fysisk prøvetryk eller en forståelsesprøve med nye læsere.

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
