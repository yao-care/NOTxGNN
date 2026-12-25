---
layout: default
title: Degarelix
parent: Kun modellprediksjon (L5)
nav_order: 121
evidence_level: L5
indication_count: 10
drugbank_id: DB06699
last_modified_at: 2026-12-25
description: "Degarelix: predikert ny indikasjon Hypertrikose (hypertrichosis) (evidensnivå L5). Opprinnelig indikasjon: Prostatakreft (Prostatic Neoplasms)"
monitor_inn: "DEGARELIX"
predicted_indications: ["hypertrichosis (disease)", "Ambras type hypertrichosis universalis congenita", "syndrome with a Dandy-Walker malformation as major feature", "malformation syndrome with odontal and/or periodontal component", "isolated genetic hair shaft abnormality", "allergic urticaria", "cold urticaria", "familial male-limited precocious puberty", "centra precocious puberty 1", "familial isolated trichomegaly"]
---

# Degarelix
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

## Degarelix: Fra prostatakreft til hypertrikose
{: .text-alpha }

## Oppsummering i én setning

Degarelix er en GnRH-reseptorantagonist som opprinnelig brukes til behandling av prostatakreft.
TxGNN-modellen forutsier at legemidlet kan ha effekt ved **hypertrikose**, men det finnes **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen er kun modellbasert.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Prostatakreft (Prostatic Neoplasms) |
| Predikert ny indikasjon | Hypertrikose (hypertrichosis) |
| TxGNN-prediksjonsscore | 0,9999 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 2 av 2) |
| Antall godkjenninger | 2 (gyldige: 2) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen (ikke) rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Degarelix (uoffisiell oversettelse): «Degareliks er en GnRH-reseptorantagonist. Det bindes reversibelt til GnRH-reseptorene i hypofysen og reduserer dermed frisettingen av gonadotropiner og følgelig testosteron.» Engelsk originaltekst: "Degarelix is a GnRH receptor antagonist. It binds reversibly to the pituitary GnRH receptors, thereby reducing the release of gonadotropins and consequently testosterone." ([DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b), versjon av 2024-01-30; hentet 2026-11-19). Basert på kjent informasjon er degarelix en GnRH-reseptorantagonist som hemmer LH og FSH og dermed reduserer produksjonen av androgener fra gonadene. Dette er grunnlaget for effekten ved hormonavhengig prostatakreft.

Sammenhengen mellom den opprinnelige og den nye indikasjonen er svak. Hypertrikose er generelt ikke androgendrevet (i motsetning til hirsutisme). Kjemisk kastrering ville snarere forventes å redusere enn å fremkalle androgenavhengig hårvekst. Den svært høye scoren (0,9999) er en grafbasert prediksjon uten støtte fra kliniske data eller litteratur, og den biologiske plausibiliteten er tvilsom.

Øvrige topp-10-prediksjoner er også uten evidens:

| Rang | Predikert indikasjon | Score | Vurdering |
|------|------|------|------|
| 2 | Ambras-type hypertrichosis universalis congenita | 0,9998 | Ingen plausibel mekanisme (TRPS1-regulering, ikke GnRH-aksen); scoren kommer fra TxGNN-modellen (deep learning) og kan gjenspeile likheter modellen har lært mellom beslektede sykdommer, ikke biologisk evidens |
| 3 | Syndrom med Dandy-Walker-malformasjon | 0,9998 | Medfødt strukturell defekt; ingen mekanistisk relevans |
| 4 | Misdannelsessyndrom med tann-/periodontal komponent | 0,9998 | Ingen kjent mekanisme; sannsynligvis nettverksnærhet |
| 5 | Isolert genetisk hårskaftavvik | 0,9998 | Strukturelle genvarianter; androgensuppresjon forventes ikke å hjelpe |
| 6 | Allergisk urtikaria | 0,9997 | Degarelix kan utløse histaminfrigjøring, så snarere et sikkerhetssignal |
| 7 | Kuldeurtikaria | 0,9986 | Samme bekymring som ved allergisk urtikaria |
| 8 | Familiær mannlig-begrenset tidlig pubertet | 0,9984 | Aktiverende LHCGR-mutasjoner; GnRH-antagonist virker oppstrøms, effekt usannsynlig |
| 9 | Sentral tidlig pubertet 1 | 0,9967 | Biologisk sammenhengende (GnRH-aksesuppresjon), men uvalidert og uten pediatriske sikkerhetsdata |
| 10 | Familiær isolert trikomegali | 0,9965 | Ingen kjent kobling til GnRH-androgenaksen |

Den mest mekanistisk sammenhengende hypotesen er sentral tidlig pubertet. Den bør betraktes som et forskningsspørsmål, ikke en etablert indikasjon.

---

## Klinisk studieevidens

Det er foreløpig ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Det foreligger foreløpig ingen relatert litteratur.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000986 | Firmagon | degarelix | Prostatic Neoplasms | Gyldig |
| EMEA/H/C/006048 | Degarelix Accord | degarelix acetate | Prostatic Neoplasms | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261201s-degarelix-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Legemidlet er markedsført, og begge godkjenningene (2 av 2) er gyldige i dag.» Faste antall og statuser for godkjenningene er fjernet (gjennomgang 2026-12-01) fordi de endrer seg med EMAs ukentlige data om sentrale EU-godkjenninger; oppdaterte antall og statuser står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx).

<!-- review:end no-lic-20261201s-degarelix-1 -->

---

<!-- review:begin no-lsmpc-20261225-degarelix-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Degarelix Accord (EMA-produktnummer EMEA/H/C/006048), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Degarelix Accord er en gonadotropinfrisettende hormon (GnRH) -antagonist for bruk hos voksne mannlige pasienter:
> - til behandling av avansert hormonavhengig prostatakreft,
> - til behandling av høyrisiko lokalisert og lokalavansert hormonavhengig prostatakreft i kombinasjon med stråleterapi,
> - som neoadjuvant behandling før stråleterapi ved høyrisiko lokalisert eller lokalavansert hormonavhengig prostatakreft.

Kilde: [Degarelix Accord — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/degarelix-accord-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/006048; preparatomtale oppdatert 20/10/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-degarelix-1 -->

## Cytotoksisitet

| Punkt | Innhold |
|------|------|
| Cytotoksisitetsklassifisering | Hormonbehandling (GnRH-antagonist), ikke et konvensjonelt cytotoksisk middel |
| Myelosuppresjonsrisiko | Ikke tilstrekkelige data; se pakningsvedlegget |
| Emetogenisitetsklassifisering | Ikke tilstrekkelige data; se pakningsvedlegget |
| Overvåkingspunkter | Se pakningsvedleggets advarsler og forholdsregler |
| Håndteringsbeskyttelse | Se pakningsvedleggets advarsler og forholdsregler |

---

## Sikkerhetsvurderinger

- **Kontraindikasjoner fra kunnskapsgrafen (ikke fra preparatomtale):** langt QT-syndrom, familiært langt QT-syndrom, torsades de pointes, leversykdom, galleblæresykdom og kaliummangel.
- **Legemiddelinteraksjoner:** 100 interaksjoner funnet. Blant de 20 som er vist i de innsamlede dataene er **alvorlige (Major)**:
  - Cisaprid
  - Dolasetron

  Mange moderate interaksjoner gjelder legemidler som kan påvirke QT-intervallet eller elektrolyttbalansen, blant annet klaritromycin, levofloksacin, ondansetron, granisetron, palonosetron, famotidin og loperamid, samt laksantia/tarmrensemidler (bisakodyl, pikosulfat, polyetylenglykol, laktulose, laktitol, magnesiumsitrat, magnesiumhydroksid, glyserin, mineralolje, lakserolje). Metronidazol er klassifisert som mindre (Minor).
- **Histaminfrigjøring:** Degarelix er kjent for histaminfrigjøring og reaksjoner på injeksjonsstedet. Dette er særlig relevant for de predikerte urtikariaindikasjonene.

Se pakningsvedlegget for fullstendig sikkerhetsinformasjon.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen om hypertrikose har kun modellstøtte (evidensnivå L5), uten kliniske studier eller litteratur, og den biologiske plausibiliteten er svak.

<!-- review:begin no-lic-20261124b-degarelix-1 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «I tillegg har legemidlet i dag kun kansellerte godkjenninger i Norge.» Fjernet: opplysningen om at godkjenningen(e) er kansellert, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-degarelix-1 -->

**For å gå videre kreves følgende:**
- Innhenting og gjennomgang av pakningsvedlegg (advarsler og kontraindikasjoner), som er en blokkerende datamangel for sikkerhetsscreening
- Data om virkningsmekanisme (MOA) fra DrugBank
- Systematisk litteratur- og studiesøk for de predikerte indikasjonene
- Dersom man vil forfølge en hypotese, bør sentral tidlig pubertet prioriteres, med prekliniske og pediatriske sikkerhetsdata
- Avklaring av eventuell tilgjengelighet i Norge

<!-- review:begin no-lic-20261124b-degarelix-2 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Avklaring av årsaken til de kansellerte godkjenningene og eventuell tilgjengelighet i Norge» Rettet: begrunnelsen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); selve oppfølgingspunktet er beholdt. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-degarelix-2 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Firmagon (degarelix) prescribing information, Ferring Pharmaceuticals Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=ab11dd8a-0fd9-4013-89ab-e114557c7e4b) |
| 2026-11-24 | Fjernet: «I tillegg har legemidlet i dag kun kansellerte godkjenninger i Norge.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Rettet: «Avklaring av årsaken til de kansellerte godkjenningene og eventuell tilgjengelighet i Norge» → «Avklaring av eventuell tilgjengelighet i Norge» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-01 | «markedsført, N av N gyldig» → fjernet (tabellen står rett over) | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Degarelix Accord lagt inn som sitat | Avsnitt med kilder lagt til | [Degarelix Accord — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/degarelix-accord-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

