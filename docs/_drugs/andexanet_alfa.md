---
layout: default
title: Andexanet Alfa
parent: Kun modellprediksjon (L5)
nav_order: 34
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Andexanet Alfa: predikert ny indikasjon Glanzmanns trombasteni (evidensnivå L5). Opprinnelig indikasjon: Legemiddelrelaterte bivirkninger og uønskede reaksjoner (reversering…"
monitor_inn: "ANDEXANET ALFA"
predicted_indications: ["Glanzmann thrombasthenia", "primary release disorder of platelets", "pseudo-von Willebrand disease", "hemophilia"]
---

# Andexanet Alfa
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **4** stk.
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

## Andexanet alfa: Fra legemiddelrelaterte bivirkninger til Glanzmanns trombasteni
{: .text-alpha }

## Oppsummering i én setning

Andexanet alfa er et motgift-legemiddel som brukes til å reversere effekten av faktor Xa-hemmere (blodfortynnende midler) ved legemiddelrelaterte bivirkninger og blødninger.
TxGNN-modellen forutsier at det kan ha effekt ved **Glanzmanns trombasteni**, men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne spesifikke indikasjonen.
Prediksjonen kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Legemiddelrelaterte bivirkninger og uønskede reaksjoner (reversering av faktor Xa-hemmere) |
| Predikert ny indikasjon | Glanzmanns trombasteni |
| TxGNN-prediksjonsscore | 0,9977 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er (eller er ikke) denne prediksjonen rimelig?

Andexanet alfa er et rekombinant, katalytisk inaktivt faktor Xa-lokkemiddel («decoy»). Det binder og fjerner direkte FXa-hemmere, og også antitrombin III–LMWH-komplekset. Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Andexanet Alfa (uoffisiell oversettelse): «Koagulasjonsfaktor Xa (rekombinant), inaktivert-zhzo utøver sin prokoagulerende effekt ved å binde og sekvestrere FXa-hemmerne rivaroksaban og apiksaban. En annen observert prokoagulerende effekt av ANDEXXA-proteinet er evnen til å binde seg til og hemme aktiviteten til vevsfaktorveihemmer (Tissue Factor Pathway Inhibitor, TFPI).» Engelsk originaltekst: "Coagulation factor Xa (recombinant), inactivated-zhzo exerts its procoagulant effect by binding and sequestering the FXa inhibitors, rivaroxaban and apixaban. Another observed procoagulant effect of the ANDEXXA protein is its ability to bind to, and inhibit the activity of, Tissue Factor Pathway Inhibitor (TFPI)." ([DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c), versjon av 2025-05-23; hentet 2026-11-19).

Glanzmanns trombasteni er en arvelig defekt i plateleintegrinet αIIbβ3 (GPIIb/IIIa), som hindrer blodplateaggregasjon. Andexanet alfa virker kun på koagulasjonskaskaden og påvirker ikke blodplateaggregasjon eller fibrinogenbinding. Det finnes dermed ingen plausibel mekanistisk sammenheng mellom den opprinnelige og den nye indikasjonen.

Den svært høye scoren (0,9977) kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede blødnings- og hemostaserelaterte sykdommer, ikke biologisk rasjonale. I tillegg har legemidlet en risiko for tromboemboliske hendelser (varsel i boks), noe som er bekymringsfullt ved en blødningslidelse som behandles med prohemostatiske midler.

Andre predikerte indikasjoner følger samme mønster:

| Predikert indikasjon | TxGNN-score | Evidensnivå | Vurdering |
|------|------|------|------|
| Primær frigjøringsforstyrrelse i blodplater | 0,9976 | L5 | Ingen mekanistisk støtte, ingen studier |
| Pseudo-von Willebrands sykdom | 0,9965 | L5 | Ingen påvirkning av GPIb–VWF-interaksjon, ingen studier |
| Hemofili | 0,9910 | L5 | Kun indirekte litteratur, ingen studier på effekt |

---

## Klinisk studieevidens

Foreløpig er det ingen relaterte kliniske studier registrert for Glanzmanns trombasteni.

---

## Litteraturevidens

Det foreligger ingen relevant litteratur for Glanzmanns trombasteni.

For den fjerde predikerte indikasjonen, hemofili, ble 9 publikasjoner funnet. De er indirekte og gjelder andexanet alfa ved antikoagulantrelaterte blødninger, ikke effekt ved hemofili:

| PMID | År | Type | Tidsskrift | Hovedfunn |
|------|-----|------|------|---------|
| [38620086](https://pubmed.ncbi.nlm.nih.gov/38620086/) | 2024 | Kohort (ANNEXA-4 delanalyse) | Circulation | Effekt og sikkerhet av andexanet alfa ved akutt gastrointestinal blødning under FXa-hemmere |
| [33742436](https://pubmed.ncbi.nlm.nih.gov/33742436/) | 2021 | Retningslinje/oversikt | Thromb Haemost | ICSH-anbefalinger for laboratoriemåling av direkte orale antikoagulantia (DOAK) |
| [31962376](https://pubmed.ncbi.nlm.nih.gov/31962376/) | 2020 | Laboratoriestudie | Haemophilia | Andexanet alfa kan nøytralisere rivaroksabans interferens i FVIII/FIX-analyser (diagnostisk relevans) |
| [31298165](https://pubmed.ncbi.nlm.nih.gov/31298165/) | 2019 | Oversikt | Curr Pharm Des | Nye hemostatiske midler og antidoter, perioperative hensyn |
| [30309890](https://pubmed.ncbi.nlm.nih.gov/30309890/) | 2018 | Oversikt | Blood | Reversering av anti-FXa-midler og udekkede behov hos traumepasienter |
| [26519420](https://pubmed.ncbi.nlm.nih.gov/26519420/) | 2016 | Oversikt | Drug Saf | Reverseringsstrategier for NOAK |
| [27254626](https://pubmed.ncbi.nlm.nih.gov/27254626/) | 2016 | Oversikt | Dtsch Med Wochenschr | Koagulasjonsforstyrrelser på intensivavdeling |
| [36819179](https://pubmed.ncbi.nlm.nih.gov/36819179/) | 2023 | Oversikt | EJHaem | Gjennomgang av lokale protokoller for bruk av andexanet alfa i Storbritannia |
| [42033142](https://pubmed.ncbi.nlm.nih.gov/42033142/) | 2026 | Posisjonserklæring | Br J Haematol | Britisk hematologiforenings posisjon om bruk av andexanet alfa |

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004108 | Ondexxya | andexanet alfa | Drug-Related Side Effects and Adverse Reactions | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-andexanet_alfa-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Ondexxya (EMA-produktnummer EMEA/H/C/004108), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Til voksne pasienter som behandles med en direkte faktor Xa (FXa)-hemmer (apiksaban eller rivaroksaban) når det er behov for reversering av antikoagulasjon på grunn av livstruende eller ukontrollert blødning.

Kilde: [Ondexxya — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ondexxya-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004108; preparatomtale oppdatert 14/11/2025; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-andexanet_alfa-1 -->

## Sikkerhetsvurderinger

- **Tromboemboliske hendelser**: Legemidlet har en risiko for tromboembolisme (varsel i boks). Dette er særlig bekymringsfullt ved blødningslidelser som behandles med prohemostatiske midler.

For øvrig sikkerhetsinformasjon, se preparatomtalen (pakningsvedlegget). Ingen legemiddelinteraksjoner ble funnet i dataene.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen mangler mekanistisk støtte, kliniske studier og direkte litteratur. Den høye TxGNN-scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk rasjonale. Legemidlet har dessuten tromboembolisk risiko.

<!-- review:begin no-lic-20261201s-andexanet_alfa-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er dessuten markedsført i Norge (1 gyldig markedsføringstillatelse av 1) og har tromboembolisk risiko.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-andexanet_alfa-1 -->

**For å gå videre kreves følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (kritisk datamangel)
- Detaljerte data om virkningsmekanisme (MOA)
- Prekliniske data som viser en eventuell effekt på blodplatefunksjon eller hemostase ved de predikerte lidelsene
- Vurdering av om en nisjesituasjon (hemofilipasienter som også bruker FXa-hemmere) er klinisk relevant
- Avklaring av regulatorisk status

<!-- review:begin no-lic-20261106-andexanet_alfa-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av regulatorisk status, siden den eneste norske godkjenningen er avregistrert» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-andexanet_alfa-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «siden den eneste norske godkjenningen er avregistrert» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Andexxa (andexanet alfa) prescribing information, AstraZeneca Pharmaceuticals LP](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=2d9d90a6-63e6-46ef-96ff-dd6519ae7b6c) |
| 2026-12-01 | «markedsført (1 av 1) og tromboembolisk risiko» → bare risikoen | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Ondexxya lagt inn som sitat | Avsnitt med kilder lagt til | [Ondexxya — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/ondexxya-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

