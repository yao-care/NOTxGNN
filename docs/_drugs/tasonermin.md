---
layout: default
title: Tasonermin
parent: Kun modellprediksjon (L5)
nav_order: 400
evidence_level: L5
indication_count: 10
last_modified_at: 2026-12-25
description: "Tasonermin: predikert ny indikasjon Prostatisk uretral urotelkarsinom (evidensnivå L5). Opprinnelig indikasjon: Sarkom"
monitor_inn: "TASONERMIN"
predicted_indications: ["prostatic urethra urothelial carcinoma", "kidney pelvis sarcomatoid transitional cell carcinoma", "infiltrating bladder urothelial carcinoma sarcomatoid variant", "renal pelvis papillary urothelial carcinoma", "HER2 positive breast carcinoma", "uterine ligament adenocarcinoma", "endocervical carcinoma", "uterine ligament serous adenocarcinoma", "adenoid cystic carcinoma of the cervix uteri", "uterine ligament clear cell adenocarcinoma"]
---

# Tasonermin
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **10** stk.
{: .fs-6 .fw-300 }

---

## Innholdsfortegnelse
{: .no_toc .text-delta }

1. TOC
{:toc}

---

<div id="pharmacist" markdown="1">

## Farmasøytens vurderingsrapport

</div>

## Tasonermin: Fra sarkom til prostatisk uretral urotelkarsinom
{: .text-alpha }

## Oppsummering i én setning

Tasonermin er rekombinant humant TNF-alfa, opprinnelig godkjent for behandling av **sarkom** (bløtdelssarkom i ekstremiteter, gitt ved isolert lemperfusjon).
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **prostatisk uretral urotelkarsinom**, men
det finnes for øyeblikket **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen er rent beregningsbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Sarkom |
| Predikert ny indikasjon | Prostatisk uretral urotelkarsinom |
| TxGNN-prediksjonsscore | 0,9981 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Tasonermin (uoffisiell oversettelse): «Ukjent». Engelsk originaltekst: "Unknown" ([ChEMBL CHEMBL2107891 (tasonermin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107891), CC BY-SA 3.0; hentet 2026-11-19). Tasonermin er kjent som rekombinant humant TNF-alfa, brukt sammen med isolert lemperfusjon ved bløtdelssarkom. Virkningen i denne bruken antas å skyldes vaskulær skade i svulsten, men dette er ikke dokumentert i dataene som er samlet for denne rapporten.

Det er ikke mulig å etablere en mekanistisk kobling mellom sarkom og urotelkarsinom i prostatisk uretra ut fra de foreliggende dataene. Den høye scoren (0,998) er en prediksjon fra TxGNN-modellen (dyp læring) alene. Systemisk TNF-alfa-toksisitet begrenser dessuten bruk utenfor regional administrering, og isolert lemperfusjon lar seg ikke overføre til svulster i urinveiene.

Flere av de øvrige topp-10-prediksjonene har et visst, men løst, slektskap med den opprinnelige indikasjonen:
- **Sarkomatoid nyrebekken-overgangscellekarsinom** og **infiltrerende blæreurotelkarsinom, sarkomatoid variant**: den sarkomatoide histologien har mesenkymale trekk som ligner sarkom, noe som kan forklare modellens prediksjon. Direkte evidens mangler.
- **HER2-positivt brystkarsinom**: TNF-alfa-signalering er kontekstavhengig og kan fremme svulstvekst, så rasjonalet er usikkert. Eksisterende HER2-målrettet behandling er svært effektiv.
- **Gynekologiske karsinomer** (livmorligament, livmorhals): scorene kommer fra TxGNN-modellen (dyp læring) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

---

## Klinisk studieevidens

Det er for øyeblikket ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det er for øyeblikket ingen relatert litteratur tilgjengelig.

<!-- review:begin no-lic-20261106-tasonermin-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Godkjenningen er avregistrert (innehaver: Belpharma s.a.).» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-tasonermin-1 -->

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000206 | Beromun | tasonermin | Sarcoma | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-tasonermin-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Beromun (EMA-produktnummer EMEA/H/C/000206), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Beromun er indisert til voksne, som tillegg til kirurgi for påfølgende fjerning av tumor for å forhindre eller forsinke amputasjon, eller palliativt ved bløtdelssarkomer i ekstremitetene som ikke lar seg fjerne kirurgisk. Brukes i kombinasjon med melfalan via mild hypertermisk isolert ekstremitetsperfusjon.

Kilde: [Beromun — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/beromun-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000206; preparatomtale oppdatert 19/10/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-tasonermin-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Biologisk kreftlegemiddel (rekombinant TNF-alfa, immunmodulerende/vaskulært virkende). Detaljert klassifisering er ikke tilgjengelig i dataene |
| Risiko for myelosuppresjon | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Emetogenisk klassifisering | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Overvåkingspunkter | Se pakningsvedlegget for advarsler og forsiktighetsregler |
| Håndteringsbeskyttelse | Følg lokale retningslinjer for håndtering av cytostatika/kreftlegemidler inntil annet er avklart |

---

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon. Det er ikke funnet registrerte legemiddelinteraksjoner i dataene som er samlet for denne rapporten. Det bør likevel bemerkes at systemisk TNF-alfa-toksisitet er en kjent begrensning ved bruk utover regional administrering.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen bygger kun på en score fra TxGNN-modellen (dyp læring) (evidensnivå L5), uten kliniske studier, litteratur eller en identifiserbar mekanistisk kobling. Scoren kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens. Systemisk toksisitet begrenser imidlertid anvendelsen. Det samme gjelder alle de ti predikerte indikasjonene.

<!-- review:begin no-lic-20261201s-tasonermin-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført i Norge (1 av 1 lisens er gyldig), men systemisk toksisitet begrenser anvendelsen.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-tasonermin-1 -->

**For å gå videre kreves følgende:**
- Innhenting og analyse av pakningsvedlegget med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Data om virkningsmekanisme (f.eks. fra DrugBank)
- Prekliniske data eller litteratur som viser en rimelig mekanisme i urotelkarsinom
- Vurdering av administrasjonsvei (regional/lokal levering) og dens gjennomførbarhet for den predikerte indikasjonen
- Avklaring av tilgjengelighet i Norge

<!-- review:begin no-lic-20261106-tasonermin-2 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av tilgjengelighet i Norge, siden eneste godkjenning er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-tasonermin-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Godkjenningen er avregistrert (innehaver: Belpharma s.a.)» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-06 | Fjernet: «siden eneste godkjenning er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL2107891 (tasonermin): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL2107891) |
| 2026-12-01 | «markedsført (1 av 1); toksisitet begrenser» → toksisitet begrenser | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Beromun lagt inn som sitat | Avsnitt med kilder lagt til | [Beromun — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/beromun-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

