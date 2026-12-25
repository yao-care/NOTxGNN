---
layout: default
title: Tenecteplase
parent: Kun modellprediksjon (L5)
nav_order: 408
evidence_level: L5
indication_count: 7
last_modified_at: 2026-12-25
monitor_inn: "TENECTEPLASE"
predicted_indications: ["congenital coronary artery anomaly", "coronary stenosis", "partial deletion of the short arm of chromosome 16", "beta-thalassemia with other manifestations", "hemolytic anemia due to glucophosphate isomerase deficiency", "pyropoikilocytosis, hereditary", "pyruvate kinase deficiency of red cells"]
description: "Tenecteplase: predikert ny indikasjon Congenital coronary artery anomaly (evidensnivå L5). Opprinnelig indikasjon: Myocardial Infarction"
---

# Tenecteplase
{: .fs-9 }

Evidensnivå: **L5** | Predikerte indikasjoner: **7** stk.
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

## Tenecteplase: Congenital coronary artery anomaly
{: .text-alpha }

## Oppsummering

Tenekteplase er et fibrinspesifikt trombolytikum (vevsplasminogenaktivator) som opprinnelig brukes til behandling av akutt hjerteinfarkt.
TxGNN-modellen forutsier at legemidlet kan være effektivt ved **posteroinferiort hjerteinfarkt**, men dette er en anatomisk undertype av den godkjente indikasjonen, ikke en reell ny indikasjon.
Det er **ingen kliniske studier** og **ingen publikasjoner** som direkte støtter denne spesifikke prediksjonen.

---

## Hurtigoversikt

| Punkt | Innhold |
|------|------|
| Opprinnelig indikasjon | Myocardial Infarction |
| Predikert ny indikasjon | Congenital coronary artery anomaly |
| TxGNN-prediksjonsscore | 0.9961 |
| Evidensnivå | L5 |
| Markedsstatus i Norge | Markedsført (gyldige tillatelser: 1 av 1) |
| Antall godkjenninger | 1 (gyldige: 1) |
| Antall tillatelser | 1 (gyldige: 1) |
| Anbefalt beslutning | Hold |

---

## Hvorfor er denne prediksjonen rimelig?

Ifølge avsnittet «Mechanism of Action» i preparatomtalen som er godkjent av amerikanske FDA (Prescribing Information), for Tenecteplase (uoffisiell oversettelse): «Tenekteplase er en modifisert form av human vevsplasminogenaktivator (tPA) som bindes til fibrin og omdanner plasminogen til plasmin. In vitro-studier viser at tenekteplasemediert omdannelse av plasminogen til plasmin er økt i nærvær av fibrin, sammenlignet med omdannelsen i fravær av fibrin.» Engelsk originaltekst: "Tenecteplase is a modified form of human tissue plasminogen activator (tPA) that binds to fibrin and converts plasminogen to plasmin. In the presence of fibrin, in vitro studies demonstrate that tenecteplase-mediated conversion of plasminogen to plasmin is increased relative to its conversion in the absence of fibrin." ([DailyMed: Tnkase (tenecteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e647640d-c395-4b4b-a0be-1162f9c21d84), versjon av 2025-12-15; hentet 2026-11-19). Basert på kjent informasjon er tenekteplase en fibrinspesifikk vevsplasminogenaktivator. Den omdanner plasminogen til plasmin, som løser opp fibrin i blodproppen som blokkerer en kransarterie. Effekten er godt dokumentert ved akutt hjerteinfarkt med ST-elevasjon.

Posteroinferiort hjerteinfarkt er en anatomisk undertype av hjerteinfarkt. Den høye scoren gjenspeiler i hovedsak overlapp med den opprinnelige indikasjonen, og ikke et nytt repurposing-signal. Mekanismen (oppløsning av trombe i den okkluderte kransarterien) er i prinsippet like relevant, men prediksjonen er i praksis en gjentakelse av den godkjente bruken.

Blant de ti øverste prediksjonene er flere uten plausibel mekanisme (for eksempel kromosomdelesjon, beta-talassemi og røde blodcellers enzymmangler).

---

## Evidens fra kliniske studier

Foreløpig er det ingen relaterte kliniske studier registrert for posteroinferiort hjerteinfarkt.

---

## Evidens fra litteratur

Foreløpig finnes det ingen relevant litteratur for denne spesifikke prediksjonen.

For øvrig predikert indikasjon på rang 5 (koronarstenose) fant man indirekte litteratur, blant annet en randomisert pilotstudie av intrakoronar tenekteplase under primær PCI (PMID 31870492, n = 40). Dette er likevel ikke evidens for hovedprediksjonen.

---

## Markedsinformasjon for Norge

<!-- licenses:begin -->

| Godkjenningsnummer | Preparatnavn (EMA) | Virkestoff(er) (EMA, engelsk) | Terapeutisk område (EMA, engelsk) | Status |
|------|------|------|------|------|
| EMEA/H/C/000306 | Metalyse | tenecteplase | Myocardial Infarction | Gyldig |

Kilde: EMA – Medicines output (sentralt godkjente legemidler til mennesker); preparatnavn, virkestoffer og terapeutisk område er gjengitt i engelsk original. Nasjonale markedsføringstillatelser (DMP) og veterinærpreparater er ikke med i disse dataene.

<!-- licenses:end -->

---

<!-- review:begin no-lsmpc-20261225-tenecteplase-1 -->

## Godkjente indikasjoner (EMA, norsk preparatomtale)

Teksten nedenfor er sitert ordrett fra punkt 4.1 Indikasjon(er) i den norske preparatomtalen (SPC) for Metalyse (EMA-produktnummer EMEA/H/C/000306), slik European Medicines Agency (EPAR product information) har publisert den. Dette er den godkjente indikasjonen for selve legemidlet — ikke en prediksjon på denne siden. Andre preparater med samme virkestoff kan ha en annen godkjent indikasjon.

> Metalyse er indisert til voksne for trombolytisk behandling ved mistanke om akutt hjerteinfarkt (AMI) med vedvarende ST-hevning eller nylig venstre grenblokk, innen 6 timer fra symptomdebut.

Kilde: [Metalyse — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/metalyse-epar-product-information_no.pdf), punkt 4.1 Indikasjon(er); EMA-produktnummer EMEA/H/C/000306; preparatomtale oppdatert 21/07/2026; lest 2026-12-25.

<!-- review:end no-lsmpc-20261225-tenecteplase-1 -->

## Sikkerhetsvurderinger

- **Legemiddelinteraksjoner**: Totalt 100 interaksjoner er registrert i dataene. Blant de som er oppført finnes følgende hovedgrupper:
  - **Alvorlige (Major)**: antikoagulantia og blodplatehemmere/relaterte midler som apiksaban, betriksaban og abciksimab, samt deferasirox, akalabrutinib, avapritinib, ibritumomab tiuksetan og tositumomab. Felles for mange er økt blødningsrisiko.
  - **Moderate**: acetylsalisylsyre, NSAID (ibuprofen, ketorolac, celekoksib, topisk diklofenak), aminokapronsyre, omega-3-fettsyrer, samt deksfenfluramin, fenfluramin og sibutramin.

Se preparatomtalen for øvrig sikkerhetsinformasjon, inkludert advarsler og kontraindikasjoner.

---

## Konklusjon og neste steg

**Beslutning: Hold**

**Begrunnelse:**
Prediksjonen er en undertype av den allerede godkjente indikasjonen og representerer ikke en ny repurposing-mulighet.

**For å gå videre trengs følgende:**
- Preparatomtale med advarsler og kontraindikasjoner (blokkerende datamangel for sikkerhetsscreening)
- Data om virkningsmekanisme (MOA) fra DrugBank
- Vurdering av mer reelle kandidatindikasjoner (for eksempel koronarstenose, der det finnes indirekte, småskala evidens for intrakoronar bruk), fortrinnsvis med kontrollerte studier

<!-- review:begin no-lic-20261106-tenecteplase-1 -->

> **Kontrollrettelse (2026-11-06)**: Opprinnelig sto det: «Avklaring av hvorfor tillatelsen er tilbakekalt/avregistrert, og om en ny tillatelse er aktuell / Vurdering av mer reelle kandidatindikasjoner (for eksempel koronarstenose, der det finnes indirekte, småskala evidens for intrakoronar bruk), fortrinnsvis med kontrollerte studier» Fjernet: opplysningen om at godkjenningene er avregistrert eller at ingen gyldig godkjenning finnes, stemte ikke med EMAs data om sentrale EU-godkjenninger (2026-11-06). Oppdaterte antall og statuser for godkjenningene står i hurtigoversikten og i lisenstabellen under markedsinformasjonen. Kilde: [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/).

<!-- review:end no-lic-20261106-tenecteplase-1 -->

<!-- review:begin log -->

## Kontrollogg

Nedenfor er kontrolloggen for denne siden: opplysninger kontrollert mot EMAs data om sentrale EU-godkjenninger. Rettelser gjelder bare grunnleggende faktaopplysninger; modellens prediksjoner, evidensnivåer og konklusjoner er ikke skrevet om. Setningen om at data om virkningsmekanismen ikke var tilgjengelige, er erstattet med et utdrag fra den oppgitte offisielle preparatomtalen eller databasen (med uoffisiell oversettelse).

| Kontrolldato | Punkt | Tiltak | Kilde |
|------|------|------|------|
| 2026-11-06 | Fjernet: «Avklaring av hvorfor tillatelsen er tilbakekalt/avregistrert, og om en ny tillatelse er aktuell» | Rettet (revidert 2026-11-24; tidligere versjon er lagret i posten) | [EMA – Medicines output: medicines report](https://www.ema.europa.eu/en/documents/report/medicines-output-medicines-report_en.xlsx); [European Medicines Agency](https://www.ema.europa.eu/) |
| 2026-11-19 | Setningen «data om virkningsmekanismen er ikke tilgjengelige» erstattet med utdrag fra amerikansk preparatomtale | Setning om manglende data om virkningsmekanismen erstattet med et utdrag med kilde | [DailyMed: Tnkase (tenecteplase) prescribing information, Genentech, Inc.](https://dailymed.nlm.nih.gov/dailymed/lookup.cfm?setid=e647640d-c395-4b4b-a0be-1162f9c21d84) |
| 2026-12-25 | Punkt 4.1 Indikasjon(er) i den norske preparatomtalen for Metalyse lagt inn som sitat | Avsnitt med kilder lagt til | [Metalyse — preparatomtale (EMA)](https://www.ema.europa.eu/no/documents/product-information/metalyse-epar-product-information_no.pdf) |

<!-- review:end log -->

## Ansvarsfraskrivelse

Dette innholdet er kun til forskningsformål og utgjør ikke medisinsk rådgivning.
Klinisk validering kreves før enhver klinisk anvendelse.

---

