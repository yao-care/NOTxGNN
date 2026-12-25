---
layout: default
title: Lonoctocog Alfa
parent: Kun modellprediksjon (L5)
nav_order: 250
evidence_level: L5
indication_count: 4
last_modified_at: 2026-12-25
description: "Lonoctocog Alfa: predikert ny indikasjon Pseudo-von Willebrand sykdom (evidensnivå L5). Opprinnelig indikasjon: Hemofili A"
monitor_inn: "LONOCTOCOG ALFA"
predicted_indications: ["pseudo-von Willebrand disease", "primary release disorder of platelets", "Glanzmann thrombasthenia", "Scott syndrome"]
---

# Lonoctocog Alfa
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

## Lonoktokog alfa: Fra hemofili A til pseudo-von Willebrand sykdom
{: .text-alpha }

## Oppsummering i én setning

Lonoktokog alfa er en rekombinant, enkeltkjedet faktor VIII med avkortet B-domene, opprinnelig utviklet for behandling av hemofili A.
TxGNN-modellen predikerer at legemidlet kan ha effekt ved **pseudo-von Willebrand sykdom**, men det finnes foreløpig **ingen kliniske studier** og **ingen publikasjoner** som støtter denne retningen. Prediksjonen er ren modellberegning.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Hemofili A |
| Predikert ny indikasjon | Pseudo-von Willebrand sykdom |
| TxGNN-prediksjonsscore | 0,9985 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

Merk: Godkjenningen EMEA/H/C/004075 er en sentral europeisk markedsføringstillatelse.

<!-- review:begin no-lic-20261124b-lonoctocog_alfa-1 -->

> **Kontrollrettelse (2026-12-01)**: Opprinnelig sto det: «Merk: Den eneste registrerte godkjenningen (EMEA/H/C/004075) er en sentral europeisk markedsføringstillatelse, og den er kansellert.» Rettet: opplysningen om at godkjenningen(e) er kansellert, er tatt ut fordi den ikke stemte med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised); resten av setningen er uendret. Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Oppdatert 2026-12-01: faste antall og statuser for godkjenningene er fjernet; oppdatert status står i hurtigoversikten og i lisenstabellen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-lonoctocog_alfa-1 -->

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge ChEMBL (EMBL-EBI) er den registrerte virkningsmekanismen for Lonoctocog Alfa (uoffisiell oversettelse): «Eksogent koagulasjonsfaktor VIII-protein». Engelsk originaltekst: "Coagulation factor VIII exogenous protein" ([ChEMBL CHEMBL4594603 (lonoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594603), CC BY-SA 3.0; hentet 2026-11-19). Basert på kjent informasjon er lonoktokog alfa et rekombinant faktor VIII-preparat (rVIII-SingleChain) med bevist effekt ved hemofili A, der det erstatter manglende faktor VIII i koagulasjonskaskaden.

Pseudo-von Willebrand sykdom (blodplatetype VWD) skyldes funksjonsøkende varianter i GP1BA. Disse øker blodplatenes GPIb-affinitet for von Willebrand-faktor (VWF) og fører til økt opprydding av høymolekylære VWF-multimerer. Faktor VIII-erstatning korrigerer ikke denne reseptordefekten. Plasmanivået av FVIII kan imidlertid bli sekundært redusert på grunn av tap av VWF, så det finnes en teoretisk kobling, men den er indirekte.

Den høye TxGNN-scoren er derfor en beregningsmessig prediksjon, uten støtte i kliniske data.

### Øvrige predikerte indikasjoner

| Rang | Sykdom | TxGNN-score | Evidensnivå | Vurdering av mekanistisk kobling |
|------|------|------|------|------|
| 2 | Primær frigjøringsforstyrrelse av blodplater | 0,9984 | L5 | Defekten ligger i blodplatene. FVIII korrigerer ikke sekresjonsdefekter. Scoren gjenspeiler trolig nærhet i nettverket mellom blødningslidelser. |
| 3 | Glanzmanns trombasteni | 0,9976 | L5 | Skyldes mangel på eller dysfunksjon av integrin αIIb/β3. Koagulasjonskaskaden er normal. Standardbehandling er blodplatetransfusjon, rekombinant FVIIa og antifibrinolytika. |
| 4 | Scotts syndrom | 0,9944 | L5 | Defekt eksponering av fosfatidylserin på aktiverte blodplater (TMEM16F/ANO6). Løs konseptuell kobling til tenase-komplekset, men FVIII forventes ikke å korrigere defekten. |

---

## Klinisk studieevidens

Foreløpig er det ingen relaterte kliniske studier registrert.

---

## Litteraturevidens

Foreløpig er det ingen relatert litteratur tilgjengelig.

---

## Informasjon om det norske markedet

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/004075 | Afstyla | lonoctocog alfa | Hemophilia A | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

<!-- review:begin no-lic-20261124b-lonoctocog_alfa-2 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «Status: kansellert.» Fjernet: opplysningen om at godkjenningen(e) er kansellert, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-lonoctocog_alfa-2 -->

---

<!-- review:begin no-lsmpc-20261225-lonoctocog_alfa-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Afstyla (EMA-produktnummer EMEA/H/C/004075), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Behandling og profylakse av blødning hos pasienter med hemofili A (medfødt faktor VIII-mangel).
> AFSTYLA kan brukes hos alle aldersgrupper.

Kilde: [Afstyla — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/afstyla-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/004075; preparatomtale oppdatert 16/10/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-lonoctocog_alfa-1 -->

## Sikkerhetsvurderinger

Se pakningsvedlegget for sikkerhetsinformasjon. Data om advarsler og kontraindikasjoner er ikke innhentet for denne rapporten, og det er ikke funnet registrerte legemiddelinteraksjoner i de samlede dataene.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Alle fire prediksjonene er på evidensnivå L5, uten kliniske studier eller publikasjoner. Den mekanistiske koblingen er svak eller indirekte, fordi de predikerte sykdommene primært skyldes blodplate- eller VWF-relaterte defekter som FVIII-erstatning ikke korrigerer.

<!-- review:begin no-lic-20261124b-lonoctocog_alfa-3 -->

> **Kontrollrettelse (2026-11-24)**: Opprinnelig sto det: «I tillegg er den eneste godkjenningen kansellert.» Fjernet: opplysningen om at godkjenningen(e) er kansellert, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-12), der godkjenningene står som gyldige (Authorised). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261124b-lonoctocog_alfa-3 -->

**For å gå videre kreves følgende:**
- Pakningsvedlegg med advarsler og kontraindikasjoner (blokkerende datamangel, hindrer sikkerhetsscreening)
- Data om virkningsmekanisme (MOA) fra DrugBank
- Prekliniske eller mekanistiske studier som viser om FVIII-erstatning har noen rolle ved sekundær FVIII-reduksjon ved pseudo-von Willebrand sykdom
- Avklaring av administrasjonsvei og forholdet til den opprinnelige indikasjonen
- Litteratursøk og søk i studieregistre med tanke på kasuistikker eller kliniske data

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra databasen ChEMBL | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde (revidert 2026-11-20; tidligere versjon er lagret i posten) | [ChEMBL CHEMBL4594603 (lonoctocog alfa): drug mechanism](https://www.ebi.ac.uk/chembl/explore/compound/CHEMBL4594603) |
| 2026-12-01 | Rettet: «Merk: Den eneste registrerte godkjenningen (EMEA/H/C/004075) er en sentral europeisk markedsføringstillatelse, og den er kansellert.» → «Merk: Den eneste registrerte godkjenningen (EMEA/H/C/004075) er en sentral europeisk markedsføringstillatelse.» | Rettet (revidert 2026-12-01; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Fjernet: «Status: kansellert.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-24 | Fjernet: «I tillegg er den eneste godkjenningen kansellert.» | Rettet | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Afstyla lagt inn som sitat | Avsnitt med kilder lagt til | [Afstyla — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/afstyla-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

